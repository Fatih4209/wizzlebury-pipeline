-- 030: daily preschool learning shorts ("Toot and friends") in the automatic pipeline.
-- kind = 'preschool': four pictures (W, F2-F4), a new Lyria song per episode (S.mp3),
-- four clips, hard cuts on the song lines, a big English word in a coloured box per shot,
-- SUBSCRIBE over the last 1.8 seconds.

create or replace function m417_internal.ps_char(p_name text)
returns text language sql immutable set search_path to '' as $$
    select case upper(p_name)
        when 'TOOT' then 'Toot, a small mint-green baby elephant with big ears and a yellow bow tie'
        when 'PIP'  then 'Pip, a tiny round yellow chick with a red beret'
        when 'TIKO' then 'Tiko, a cuddly baby tiger cub with a blue scarf'
        when 'LULU' then 'Lulu, a toddler with two brown hair buns and coral-pink overalls'
        when 'BOBO' then 'Bobo, a freckled toddler with an orange curl and a blue t-shirt'
        when 'KAI'  then 'Kai, a brown-skinned toddler with round orange glasses and a yellow hoodie'
        when 'ZIZI' then 'Zizi, a toddler with a short dark bob, a purple flower clip and a lilac polka-dot dress'
        when 'ROSE' then 'Grandma Rose, a kind round grandmother'
        else initcap(p_name) end;
$$;

create or replace function m417_internal.ps_ref(p_name text)
returns text language sql stable security definer set search_path to '' as $$
    select m417_internal.as_set('storage_base') || 'preschool/chars/'
           || case upper(p_name) when 'ROSE' then 'GRANNY' else upper(p_name) end || '_REF_V1.jpg';
$$;

create or replace function m417_internal.as_prompts_preschool(p_code text, p_spec jsonb)
returns jsonb language plpgsql stable security definer set search_path to '' as $$
declare
    v_base text := m417_internal.as_set('storage_base');
    v_dir text := v_base || 'auto/' || p_code || '/';
    v_cast text[];
    v_descs text;
    v_refs jsonb;
    v_frames jsonb := '[]'::jsonb;
    v_clips jsonb := '[]'::jsonb;
    v_expected jsonb := '[]'::jsonb;
    v_words jsonb := '[]'::jsonb;
    v_shot jsonb;
    v_lines jsonb := p_spec -> 'lines';
    v_key text;
    v_song text;
    i integer;
begin
    select array_agg(upper(x)) into v_cast from jsonb_array_elements_text(p_spec -> 'cast') x;
    if coalesce(array_length(v_cast, 1), 0) not between 1 and 5 then
        raise exception 'PS_SPEC: cast needs one to five characters';
    end if;
    if jsonb_array_length(coalesce(p_spec -> 'shots', '[]')) <> 4 or jsonb_array_length(coalesce(v_lines, '[]')) <> 4 then
        raise exception 'PS_SPEC: four shots and four song lines are needed';
    end if;
    select string_agg(m417_internal.ps_char(c), '; '), jsonb_agg(m417_internal.ps_ref(c))
      into v_descs, v_refs from unnest(v_cast) c;

    for i in 1..4 loop
        v_shot := p_spec -> 'shots' -> (i - 1);
        v_key := case when i = 1 then 'W' else 'F' || i end;
        v_frames := v_frames || jsonb_build_object(
            'key', v_key,
            'refs', case when i = 1 then v_refs else v_refs || to_jsonb(v_dir || 'W.jpg') end,
            'prompt',
            'Draw one still picture, vertical 9:16, premium 3D animated preschool cartoon, soft rounded Pixar-like style, '
            || 'bright cheerful saturated colours, soft warm sunlight. '
            || 'Characters, matching the reference pictures exactly (same face, hair, colours and clothes): ' || v_descs || '. '
            || 'Place: ' || (p_spec ->> 'place') || ' '
            || 'The picture: ' || (v_shot ->> 'see') || ' '
            || 'Big friendly eyes, happy expressive faces, whole bodies visible, the characters fill the lower two thirds of the picture; '
            || 'the top fifth is calm sky, wall or background so a caption can sit there. '
            || case when i > 1 then 'The last reference picture is the first shot of this same video: keep exactly the same place, light and characters. ' else '' end
            || 'No text, letters, numbers, signs, logos, labels, mirrors or screens anywhere in the picture.');
        v_clips := v_clips || jsonb_build_object(
            'key', 'C' || i, 'frame', v_key,
            'prompt',
            'The video starts exactly from this picture and stays one continuous shot. 3D animated preschool cartoon, soft Pixar-like style. '
            || 'The movement begins in the very first moment. ' || (v_shot ->> 'move') || ' '
            || 'Everybody keeps the same look the whole time. Lively, bouncy, joyful motion, gentle camera. '
            || 'No text appears. Happy music, no speech.');
        v_words := v_words || jsonb_build_object('word', v_shot ->> 'word', 'color', coalesce(v_shot ->> 'color',
                         (array['#FFD54A','#E53935','#1E88E5','#43A047'])[i]));
        v_expected := v_expected || to_jsonb(format('Shot %s: %s The song sings: "%s". The caption shows %s.',
                         i, v_shot ->> 'expect', v_lines ->> (i - 1), v_shot ->> 'word'));
    end loop;

    v_song := 'Write and perform an original, brand-new children''s learning song for toddlers. Style: '
        || coalesce(p_spec ->> 'music', 'bright bouncy nursery rhyme with ukulele and xylophone')
        || '. Tempo 128 BPM, happy major key. Sung clearly and slowly in English by a cheerful children''s choir. '
        || 'The singing starts right on the first beat. Exactly four short lines, one line every two bars (about every 3.7 seconds), each sung once with a tiny pause, '
        || 'then a short happy instrumental ending. Lyrics:'
        || E'\n1. ' || (v_lines ->> 0) || E'\n2. ' || (v_lines ->> 1) || E'\n3. ' || (v_lines ->> 2) || E'\n4. ' || (v_lines ->> 3);
    v_frames := v_frames || jsonb_build_object('key', 'S', 'ext', '.mp3', 'webhook', 'webhook_music',
        'body', jsonb_build_object('bucket', 'public-refs', 'path', 'auto/' || p_code || '/S.mp3', 'prompt', v_song));

    return jsonb_build_object('preschool', true, 'aspect', '9:16', 'seconds', 15.4,
        'frames', v_frames, 'clips', v_clips, 'words', v_words, 'lines', v_lines,
        'song', jsonb_build_object('src', v_dir || 'S.mp3'), 'expected', v_expected);
end;
$$;

create or replace function m417_internal.as_render_preschool(p_code text, p_prompts jsonb)
returns jsonb language plpgsql stable security definer set search_path to '' as $$
declare
    v_dir text := m417_internal.as_set('storage_base') || 'auto/' || p_code || '/';
    v_cut numeric[] := array[0, 3.85, 7.55, 11.3, 15.4];
    v_video jsonb := '[]'::jsonb;
    v_text jsonb := '[]'::jsonb;
    v_w jsonb;
    v_ink text;
    v_start numeric;
    i integer;
begin
    for i in 1..4 loop
        v_video := v_video || jsonb_build_object(
            'asset', jsonb_build_object('type', 'video', 'src', v_dir || 'C' || i || '.mp4', 'volume', 0, 'trim', 0.2),
            'start', v_cut[i], 'length', v_cut[i + 1] - v_cut[i], 'fit', 'cover');
        v_w := p_prompts -> 'words' -> (i - 1);
        v_ink := case when upper(v_w ->> 'color') in ('#FFD54A', '#FFC107', '#FFEB3B', '#FFFFFF', '#FDD835') then '#3B2A00' else '#FFFFFF' end;
        v_start := v_cut[i] + case when i = 1 then 0.5 else 0.15 end;
        v_text := v_text || jsonb_build_object(
            'asset', jsonb_build_object('type', 'html',
                'html', '<p>' || replace(replace(v_w ->> 'word', '&', '&amp;'), '<', '&lt;') || '</p>',
                'css', 'p { font-family: "Montserrat ExtraBold"; color: ' || v_ink || '; font-size: '
                       || case when i = 1 or length(v_w ->> 'word') > 9 then '56' else '86' end || 'px; text-align: center; }',
                'width', 900, 'height', case when i = 1 then 120 else 150 end,
                'background', v_w ->> 'color', 'position', 'center'),
            'start', v_start, 'length', v_cut[i + 1] - v_start,
            'position', 'top', 'offset', jsonb_build_object('x', 0, 'y', -0.07),
            'transition', jsonb_build_object('in', 'zoom'));
    end loop;
    return jsonb_build_object(
        'timeline', jsonb_build_object('background', '#000000', 'tracks', jsonb_build_array(
            jsonb_build_object('clips', jsonb_build_array(jsonb_build_object(
                'asset', jsonb_build_object('type', 'html',
                    'html', '<p>' || coalesce(m417_internal.as_set('subscribe_text'), 'SUBSCRIBE') || '</p>',
                    'css', 'p { font-family: "Montserrat ExtraBold"; color: #ffffff; font-size: 62px; text-align: center; }',
                    'width', 600, 'height', 140, 'background', '#FF0000', 'position', 'center'),
                'start', 13.6, 'length', 1.8, 'position', 'bottom',
                'offset', jsonb_build_object('x', 0, 'y', 0.24),
                'transition', jsonb_build_object('in', 'slideUp')))),
            jsonb_build_object('clips', v_text),
            jsonb_build_object('clips', v_video),
            jsonb_build_object('clips', jsonb_build_array(jsonb_build_object(
                'asset', jsonb_build_object('type', 'audio', 'src', p_prompts -> 'song' ->> 'src', 'volume', 1, 'effect', 'fadeOut'),
                'start', 0, 'length', 15.4))))),
        'output', jsonb_build_object('format', 'mp4', 'aspectRatio', '9:16', 'resolution', '1080', 'fps', 24));
end;
$$;

-- hook the new kind into the existing functions (text patches, each must apply exactly once)
do $patch$
declare
    v text;
begin
    -- as_prompts: dispatch
    v := pg_get_functiondef('m417_internal.as_prompts'::regproc);
    if position('as_prompts_preschool' in v) = 0 then
        v := replace(v, E'begin\n    if p_spec ->> ''kind'' = ''dance'' then',
            E'begin\n    if p_spec ->> ''kind'' = ''preschool'' then\n        return m417_internal.as_prompts_preschool(p_code, p_spec);\n    end if;\n    if p_spec ->> ''kind'' = ''dance'' then');
        if position('as_prompts_preschool' in v) = 0 then raise exception 'patch as_prompts failed'; end if;
        execute v;
    end if;

    -- as_request: items with their own webhook and file ending (the song)
    v := pg_get_functiondef('m417_internal.as_request'::regproc);
    if position('v_item ? ''webhook''' in v) = 0 then
        v := replace(v, $a$v_file := (v_item ->> 'key') || case when p_kind = 'frames' then '.jpg' else '.mp4' end;$a$,
                        $a$v_file := (v_item ->> 'key') || coalesce(v_item ->> 'ext', case when p_kind = 'frames' then '.jpg' else '.mp4' end);$a$);
        v := replace(v, E'            if p_kind = ''frames'' then\n                perform m417_internal.as_post(m417_internal.as_set(''webhook_frame'')',
                        E'            if v_item ? ''webhook'' then\n                perform m417_internal.as_post(m417_internal.as_set(v_item ->> ''webhook''), v_item -> ''body'');\n            elsif p_kind = ''frames'' then\n                perform m417_internal.as_post(m417_internal.as_set(''webhook_frame'')');
        if position('v_item ? ''webhook''' in v) = 0 or position('v_item ->> ''ext''' in v) = 0 then raise exception 'patch as_request failed'; end if;
        execute v;
    end if;

    -- as_render_request: dispatch
    v := pg_get_functiondef('m417_internal.as_render_request'::regproc);
    if position('as_render_preschool' in v) = 0 then
        v := replace(v, E'begin\n    if coalesce((p_prompts ->> ''episode'')::boolean, false) then',
            E'begin\n    if p_prompts ? ''preschool'' then\n        return m417_internal.as_render_preschool(p_code, p_prompts);\n    end if;\n    if coalesce((p_prompts ->> ''episode'')::boolean, false) then');
        if position('as_render_preschool' in v) = 0 then raise exception 'patch as_render_request failed'; end if;
        execute v;
    end if;

    -- as_qc_prompt: inspector text for the learning songs
    v := pg_get_functiondef('m417_internal.as_qc_prompt'::regproc);
    if position('preschool learning song' in v) = 0 then
        v := replace(v, E'select case when coalesce((p_prompts ->> ''episode'')::boolean, false) then',
            E'select case when p_prompts ? ''preschool'' then\n'
            || $q$        'You are the quality inspector of a cartoon channel for toddlers. Watch this 15-second vertical preschool learning song video with its sound and judge it strictly. It has four shots joined with hard cuts; a children''s song is the soundtrack; the characters dance and do not need to sing on screen; each shot has one big English word in a coloured caption box at the top, and that caption is wanted.'
        || E'\nExpected, in this order:'
        || (select string_agg(E'\n' || e.ord || ') ' || e.value, '' order by e.ord)
            from jsonb_array_elements_text(p_prompts -> 'expected') with ordinality e(value, ord))
        || E'\nAnswer FAIL if any of these is true: there is no song, or it is distorted, or the sung words are clearly different from the expected lines; a caption names something that is clearly not in its shot; there is text, letters or numbers inside the picture itself (the coloured captions and the red SUBSCRIBE button do not count); a face, a hand, a trunk or a body is deformed or changes into another one; a character looks different from one shot to the next; a character is duplicated or vanishes in the middle of a shot; a part is frozen or black; anything is scary or unsuitable for toddlers. If a caption comes more than two seconds before or after the line that sings its word, list it as a problem and lower the score. Otherwise answer PASS.'
        || E'\nReturn exactly this JSON and nothing else: {"verdict": "PASS or FAIL", "score": 0, "heard": [""], "problems": [""]}. score is 0 to 100; heard lists the words you actually hear, in order.'
    when coalesce((p_prompts ->> 'episode')::boolean, false) then$q$);
        if position('preschool learning song' in v) = 0 then raise exception 'patch as_qc_prompt failed'; end if;
        execute v;
    end if;
end
$patch$;
