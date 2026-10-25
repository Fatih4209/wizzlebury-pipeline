-- 031: the film follows the song. Before the render, Gemini listens to S.mp3 and gives the start of every
-- sung line; the cuts, captions and SUBSCRIBE are placed on those seconds (stored in spec.timing).

create or replace function m417_internal.ps_timing_ready(p_id uuid)
returns boolean language plpgsql security definer set search_path to '' as $$
declare
    r public.auto_shorts;
    v_found boolean;
    v_status integer;
    v_content text;
    v_body jsonb;
    v_tries integer;
    v_prompt text;
begin
    select a.* into r from public.auto_shorts a where a.id = p_id;
    if coalesce(r.spec ->> 'kind', '') <> 'preschool' or r.spec ? 'timing' then
        return true;
    end if;
    v_tries := coalesce((r.data ->> 'timing_tries')::integer, 0);
    if r.data ? 'timing_req' then
        select true, h.status_code, h.content into v_found, v_status, v_content
        from net._http_response h where h.id = (r.data ->> 'timing_req')::bigint;
        if coalesce(v_found, false) then
            begin
                v_body := v_content::jsonb;
            exception when others then
                v_body := null;
            end;
            if v_status = 200 and jsonb_typeof(v_body -> 'starts') = 'array' and jsonb_array_length(v_body -> 'starts') = 4
               and (v_body ->> 'end') ~ '^[0-9]+(\.[0-9]+)?$'
               and (select bool_and(x ~ '^[0-9]+(\.[0-9]+)?$') from jsonb_array_elements_text(v_body -> 'starts') x)
               and (v_body -> 'starts' ->> 3)::numeric > (v_body -> 'starts' ->> 0)::numeric
               and (v_body ->> 'end')::numeric > (v_body -> 'starts' ->> 3)::numeric then
                update public.auto_shorts set spec = spec || jsonb_build_object('timing', v_body - 'heard'), updated_at = now() where id = p_id;
                return true;
            end if;
        elsif (r.data ->> 'timing_at')::timestamptz > now() - interval '4 minutes' then
            return false;
        end if;
    end if;
    if v_tries >= 2 then
        -- no usable answer twice: fall back to the classic 128 BPM grid
        update public.auto_shorts set spec = spec || jsonb_build_object('timing', jsonb_build_object(
            'starts', jsonb_build_array(0.2, 3.9, 7.6, 11.4), 'end', 15.4, 'fallback', true)), updated_at = now() where id = p_id;
        return true;
    end if;
    v_prompt := 'Listen to this children''s song. It should sing these four lines in this order: '
        || (select string_agg(o || ') ' || l, ' ' order by o) from jsonb_array_elements_text(r.spec -> 'lines') with ordinality t(l, o))
        || ' For each line give the second (with one decimal) where its first sung word starts, and the second where the music ends.'
        || ' Return exactly this JSON and nothing else: {"starts": [0.0, 0.0, 0.0, 0.0], "end": 0.0, "heard": ["the lines you actually hear"]}';
    update public.auto_shorts set data = data || jsonb_build_object(
        'timing_tries', v_tries + 1, 'timing_at', now(),
        'timing_req', m417_internal.as_post(m417_internal.as_set('webhook_qc'), jsonb_build_object(
            'video_url', m417_internal.as_set('storage_base') || 'auto/' || r.code || '/S.mp3',
            'path', 'auto/' || r.code || '/S_listen.mp3', 'prompt', v_prompt), 170000)),
        updated_at = now()
    where id = p_id;
    return false;
end;
$$;

create or replace function m417_internal.as_render_preschool(p_code text, p_prompts jsonb)
returns jsonb language plpgsql stable security definer set search_path to '' as $$
declare
    v_dir text := m417_internal.as_set('storage_base') || 'auto/' || p_code || '/';
    v_t jsonb := coalesce(p_prompts -> 'timing', '{"starts":[0.2,3.9,7.6,11.4],"end":15.4}'::jsonb);
    v_t0 numeric;
    v_end numeric;
    v_cut numeric[];
    v_video jsonb := '[]'::jsonb;
    v_text jsonb := '[]'::jsonb;
    v_w jsonb;
    v_ink text;
    v_start numeric;
    i integer;
begin
    v_t0 := greatest((v_t -> 'starts' ->> 0)::numeric - 0.4, 0);
    v_end := least((v_t ->> 'end')::numeric - v_t0 + 0.3, 30);
    v_cut := array[0,
        (v_t -> 'starts' ->> 1)::numeric - v_t0 - 0.15,
        (v_t -> 'starts' ->> 2)::numeric - v_t0 - 0.15,
        (v_t -> 'starts' ->> 3)::numeric - v_t0 - 0.15,
        v_end];
    for i in 1..4 loop
        v_video := v_video || jsonb_build_object(
            'asset', jsonb_build_object('type', 'video', 'src', v_dir || 'C' || i || '.mp4', 'volume', 0, 'trim', 0.2),
            'start', v_cut[i], 'length', least(v_cut[i + 1] - v_cut[i], 7.6), 'fit', 'cover');
        v_w := p_prompts -> 'words' -> (i - 1);
        v_ink := case when upper(v_w ->> 'color') in ('#FFD54A', '#FFC107', '#FFEB3B', '#FFFFFF', '#FDD835') then '#3B2A00' else '#FFFFFF' end;
        v_start := v_cut[i] + case when i = 1 then 0.3 else 0.15 end;
        v_text := v_text || jsonb_build_object(
            'asset', jsonb_build_object('type', 'html',
                'html', '<p>' || replace(replace(v_w ->> 'word', '&', '&amp;'), '<', '&lt;') || '</p>',
                'css', 'p { font-family: "Montserrat ExtraBold"; color: ' || v_ink || '; font-size: '
                       || case when i = 1 or length(v_w ->> 'word') > 9 then '66' else '96' end || 'px; text-align: center; }',
                'width', 900, 'height', case when i = 1 then 120 else 150 end,
                'background', v_w ->> 'color', 'position', 'center'),
            'start', v_start, 'length', least(v_cut[i + 1] - v_cut[i], 7.6) - (v_start - v_cut[i]),
            'position', 'top', 'offset', jsonb_build_object('x', 0, 'y', -0.07),
            'transition', jsonb_build_object('in', 'fade'));
    end loop;
    return jsonb_build_object(
        'timeline', jsonb_build_object('background', '#000000', 'tracks', jsonb_build_array(
            jsonb_build_object('clips', jsonb_build_array(jsonb_build_object(
                'asset', jsonb_build_object('type', 'html',
                    'html', '<p>' || coalesce(m417_internal.as_set('subscribe_text'), 'SUBSCRIBE') || '</p>',
                    'css', 'p { font-family: "Montserrat ExtraBold"; color: #ffffff; font-size: 62px; text-align: center; }',
                    'width', 600, 'height', 140, 'background', '#FF0000', 'position', 'center'),
                'start', v_end - 1.8, 'length', 1.8, 'position', 'bottom',
                'offset', jsonb_build_object('x', 0, 'y', 0.24),
                'transition', jsonb_build_object('in', 'slideUp')))),
            jsonb_build_object('clips', v_text),
            jsonb_build_object('clips', v_video),
            jsonb_build_object('clips', jsonb_build_array(jsonb_build_object(
                'asset', jsonb_build_object('type', 'audio', 'src', p_prompts -> 'song' ->> 'src', 'trim', v_t0, 'volume', 1, 'effect', 'fadeOut'),
                'start', 0, 'length', v_end))))),
        'output', jsonb_build_object('format', 'mp4', 'aspectRatio', '9:16', 'resolution', '1080', 'fps', 24));
end;
$$;

do $patch$
declare v text;
begin
    -- prompts carry the timing to the render
    v := pg_get_functiondef('m417_internal.as_prompts_preschool'::regproc);
    if position('''timing''' in v) = 0 then
        v := replace(v, $a$'song', jsonb_build_object('src', v_dir || 'S.mp3'), 'expected', v_expected);$a$,
                        $a$'song', jsonb_build_object('src', v_dir || 'S.mp3'), 'expected', v_expected)
        || case when p_spec ? 'timing' then jsonb_build_object('timing', p_spec -> 'timing') else '{}'::jsonb end;$a$);
        if position('''timing''' in v) = 0 then raise exception 'patch prompts failed'; end if;
        execute v;
    end if;
    -- the render waits for the timing
    v := pg_get_functiondef('public.auto_shorts_tick'::regproc);
    if position('ps_timing_ready' in v) = 0 then
        v := replace(v, E'v_missing := m417_internal.as_request(r.id, ''clips'', array[''*''], false);\n        if coalesce(array_length(v_missing, 1), 0) = 0 then',
                        E'v_missing := m417_internal.as_request(r.id, ''clips'', array[''*''], false);\n        if coalesce(array_length(v_missing, 1), 0) = 0 and m417_internal.ps_timing_ready(r.id) then\n            select a.spec into r.spec from public.auto_shorts a where a.id = r.id;');
        if position('ps_timing_ready' in v) = 0 then raise exception 'patch tick failed'; end if;
        execute v;
    end if;
    v := pg_get_functiondef('m417_internal.as_qc_prompt'::regproc);
    if position('Watch this 15-second vertical' in v) > 0 then
        execute replace(v, 'Watch this 15-second vertical', 'Watch this short vertical');
    end if;
end
$patch$;
