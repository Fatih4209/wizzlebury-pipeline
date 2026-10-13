-- =====================================================================
-- M417 / WIZZLEBURY  -  020 the episode: one 2-minute 16:9 film from shots
--
-- 13 October, the owner's production document "EPISODE 01: THE FORGOTTEN
-- HOMEWORK": 120 seconds, 16:9, 8 scenes with cuts, populated classroom,
-- school uniforms, published to the channel. The extend chain of 019 was
-- dropped: the model bills the whole grown video at every extension and the
-- file outgrew the 50 MB storage limit. An episode is now made of 10-second
-- shots, each from its own first picture (refs: the five children, the
-- teacher, the father, the locked classroom and the approved layout
-- picture; every later picture also gets the first one for continuity),
-- joined with hard cuts, a "TO BE CONTINUED..." card and quiet music.
--
-- kind 'episode' in as_prompts; clips go out with aspect 16:9 (the Make
-- clip scenario maps it); the render is 16:9 without fades and without the
-- SUBSCRIBE button; the check is told about cuts; an episode may be READY
-- without the stored copy (a 2-minute 1080p film is bigger than the 50 MB
-- storage limit) and is then published from the render address.
-- Safe to run more than once.
-- =====================================================================
begin;

create or replace function m417_internal.as_prompts_episode(p_code text, p_spec jsonb)
 returns jsonb language plpgsql stable security definer set search_path to ''
as $function$
declare
    v_base text := m417_internal.as_set('storage_base');
    v_dir text := v_base || 'auto/' || p_code || '/';
    v_aspect text := coalesce(p_spec ->> 'aspect', '16:9');
    v_refs jsonb;
    v_shot jsonb;
    v_frames jsonb := '[]'::jsonb;
    v_clips jsonb := '[]'::jsonb;
    v_expected jsonb := '[]'::jsonb;
    v_total integer := 0;
    v_frame text;
    v_pl public.auto_places;
    v_style text;
begin
    if jsonb_typeof(p_spec -> 'shots') <> 'array' or jsonb_array_length(p_spec -> 'shots') = 0 then
        raise exception 'AUTO_SPEC: an episode needs shots';
    end if;
    if p_spec -> 'shots' -> 0 ->> 'key' is distinct from 'W' then
        raise exception 'AUTO_SPEC: the first shot of an episode has the key W';
    end if;
    select p.* into v_pl from public.auto_places p where p.code = upper(coalesce(p_spec ->> 'place_ref', 'CLASSROOM_REVERSE'));
    if not found then
        raise exception 'AUTO_SPEC: unknown place_ref';
    end if;
    v_style := 'Draw one still picture, ' || case when v_aspect = '16:9' then 'horizontal 16:9 widescreen' else 'vertical 9:16' end
        || ', premium cinematic 3D animated family comedy, soft rounded Pixar-like style, warm cinematic morning light, expressive faces, detailed background. ';
    -- 1-5 the children, 6 the teacher, 7 the father, 8 the room, 9 the approved layout
    v_refs := jsonb_build_array(
        jsonb_build_object('upload_format', 'url', 'uri', v_base || 'MIA_REF_V2.png', 'mimeType', 'image/png'),
        jsonb_build_object('upload_format', 'url', 'uri', v_base || 'FATIH_REF_V8.png', 'mimeType', 'image/png'),
        jsonb_build_object('upload_format', 'url', 'uri', v_base || 'TOMBIK_REF_V1.png', 'mimeType', 'image/png'),
        jsonb_build_object('upload_format', 'url', 'uri', v_base || 'OMER_REF_V1.png', 'mimeType', 'image/png'),
        jsonb_build_object('upload_format', 'url', 'uri', v_base || 'BRUCE_REF_V1.png', 'mimeType', 'image/png'),
        jsonb_build_object('upload_format', 'url', 'uri', v_base || 'auto/refs/TEACHER_REF_V1.jpg', 'mimeType', 'image/jpeg'),
        jsonb_build_object('upload_format', 'url', 'uri', v_base || 'auto/refs/DAD_REF_V1.jpg', 'mimeType', 'image/jpeg'),
        jsonb_build_object('upload_format', 'url', 'uri', v_base || v_pl.ref_file, 'mimeType', 'image/png'))
        || case when coalesce(p_spec ->> 'layout_ref', '') <> ''
                then jsonb_build_array(jsonb_build_object('upload_format', 'url', 'uri', v_base || (p_spec ->> 'layout_ref'), 'mimeType', 'image/jpeg'))
                else '[]'::jsonb end;

    for v_shot in select x from jsonb_array_elements(p_spec -> 'shots') x loop
        if coalesce(btrim(v_shot ->> 'frame'), '') = '' or coalesce(btrim(v_shot ->> 'clip'), '') = '' then
            raise exception 'AUTO_SPEC: shot % needs frame and clip', v_shot ->> 'key';
        end if;
        v_frame := v_style
            || coalesce(p_spec ->> 'cast_block', '') || ' '
            || coalesce(p_spec ->> 'room', '') || ' '
            || coalesce(p_spec ->> 'uniform', '') || ' '
            || case when (v_shot ->> 'key') <> 'W'
                    then 'The tenth reference image is an earlier frame of the same film: the classroom, the seating, the classmates, the uniforms and every face look exactly as there. '
                    else '' end
            || 'THIS FRAME: ' || btrim(v_shot ->> 'frame') || ' '
            || 'Faces, hair, eyes, skin and body shapes of every character exactly as in their reference images. Everybody who is in the picture is fully visible with the face clear, mouths closed. No animals, no numbers or logos on the clothes, posters and boards only as in the room reference image, nothing new written anywhere.';
        v_frames := v_frames || jsonb_build_object('key', v_shot ->> 'key',
            'refs', v_refs || case when (v_shot ->> 'key') <> 'W'
                                   then jsonb_build_array(jsonb_build_object('upload_format', 'url', 'uri', v_dir || 'W.jpg', 'mimeType', 'image/jpeg'))
                                   else '[]'::jsonb end,
            'prompt', v_frame);
        v_clips := v_clips || jsonb_build_object('key', 'C' || (v_shot ->> 'key'), 'frame', v_shot ->> 'key',
            'seconds', coalesce((v_shot ->> 'seconds')::integer, 10),
            'prompt', 'The video starts exactly from this picture and is one shot of about ' || coalesce((v_shot ->> 'seconds')::integer, 10)
                || ' seconds, ' || case when v_aspect = '16:9' then 'horizontal 16:9' else 'vertical 9:16' end
                || ', premium cinematic 3D animated family comedy for children, polished animation, expressive facial acting, natural body movement. The movement begins in the very first moment. '
                || coalesce(p_spec ->> 'people', '') || ' '
                || btrim(v_shot ->> 'clip') || ' '
                || coalesce(p_spec ->> 'voices', '')
                || ' Only the person named for a line speaks it, the mouth moves exactly with the English words. The background classmates keep reading, writing and whispering naturally, they never move in sync. Every face and all clothes stay exactly as in the first picture, nobody new appears unless named. Sound: '
                || coalesce(v_shot ->> 'sounds', 'natural classroom sounds') || ', a natural classroom room tone. No narrator, no music, no subtitles, no new text or writing appears anywhere.');
        v_expected := v_expected || coalesce(v_shot -> 'expect', '[]'::jsonb);
        v_total := v_total + coalesce((v_shot ->> 'seconds')::integer, 10);
    end loop;

    return jsonb_build_object('frames', v_frames, 'clips', v_clips, 'expected', v_expected, 'seconds', v_total,
        'aspect', v_aspect, 'episode', true, 'end_card', coalesce(p_spec ->> 'end_card', ''));
end;
$function$;

-- dispatch
do $do$
declare v_def text;
begin
    select pg_get_functiondef(p.oid) into v_def from pg_proc p join pg_namespace n on n.oid = p.pronamespace
    where n.nspname = 'm417_internal' and p.proname = 'as_prompts' and pg_get_function_identity_arguments(p.oid) = 'p_code text, p_spec jsonb';
    if position('as_prompts_episode' in v_def) = 0 then
        execute replace(v_def,
            $a$    if p_spec ->> 'kind' = 'onetake' then$a$,
            $a$    if p_spec ->> 'kind' = 'episode' then
        return m417_internal.as_prompts_episode(p_code, p_spec);
    end if;
    if p_spec ->> 'kind' = 'onetake' then$a$);
    end if;
end $do$;

-- the clip request carries the aspect ratio
do $do$
declare v_def text;
begin
    select pg_get_functiondef(p.oid) into v_def from pg_proc p join pg_namespace n on n.oid = p.pronamespace
    where n.nspname = 'm417_internal' and p.proname = 'as_request';
    if position('''aspect''' in v_def) = 0 then
        v_def := replace(v_def,
            $a$'prompt', v_item ->> 'prompt', 'images', v_item -> 'refs'));$a$,
            $a$'prompt', v_item ->> 'prompt', 'images', v_item -> 'refs', 'aspect', coalesce(v_p ->> 'aspect', '9:16')));$a$);
        execute replace(v_def,
            $a$'image_url', v_dir || (v_item ->> 'frame') || '.jpg'));$a$,
            $a$'image_url', v_dir || (v_item ->> 'frame') || '.jpg', 'aspect', coalesce(v_p ->> 'aspect', '9:16')));$a$);
    end if;
end $do$;

-- the episode render: hard cuts, 16:9, end card, quiet music, no button
create or replace function m417_internal.as_render_episode(p_code text, p_prompts jsonb)
 returns jsonb language plpgsql stable security definer set search_path to ''
as $function$
declare
    v_dir text := m417_internal.as_set('storage_base') || 'auto/' || p_code || '/';
    v_clips jsonb := '[]'::jsonb;
    v_clip jsonb;
    v_at numeric := 0;
    v_tracks jsonb;
    v_card text := coalesce(p_prompts ->> 'end_card', '');
    v_aspect text := coalesce(p_prompts ->> 'aspect', '16:9');
begin
    for v_clip in select * from jsonb_array_elements(p_prompts -> 'clips') loop
        v_clips := v_clips || jsonb_build_object(
            'asset', jsonb_build_object('type', 'video', 'src', v_dir || (v_clip ->> 'key') || '.mp4', 'volume', 1),
            'start', v_at, 'length', (v_clip ->> 'seconds')::numeric, 'fit', 'cover');
        v_at := v_at + (v_clip ->> 'seconds')::numeric;
    end loop;
    v_tracks := jsonb_build_array(jsonb_build_object('clips', v_clips));
    if v_card <> '' then
        v_tracks := jsonb_build_array(jsonb_build_object('clips', jsonb_build_array(jsonb_build_object(
            'asset', jsonb_build_object('type', 'html', 'html', '<p>' || v_card || '</p>',
                'css', 'p { font-family: "Montserrat ExtraBold"; color: #ffffff; font-size: 72px; text-align: center; }',
                'width', case when v_aspect = '16:9' then 1920 else 1080 end,
                'height', case when v_aspect = '16:9' then 1080 else 1920 end,
                'background', '#000000', 'position', 'center'),
            'start', v_at, 'length', 2.5, 'transition', jsonb_build_object('in', 'fade'))))) || v_tracks;
        v_at := v_at + 2.5;
    end if;
    return jsonb_build_object(
        'timeline', jsonb_build_object(
            'background', '#000000',
            'soundtrack', jsonb_build_object('src', m417_internal.as_set('music_url'), 'effect', 'fadeOut', 'volume', 0.08),
            'tracks', v_tracks),
        'output', jsonb_build_object('format', 'mp4', 'aspectRatio', v_aspect, 'resolution', '1080', 'fps', 24));
end;
$function$;

do $do$
declare v_def text;
begin
    select pg_get_functiondef(p.oid) into v_def from pg_proc p join pg_namespace n on n.oid = p.pronamespace
    where n.nspname = 'm417_internal' and p.proname = 'as_render_request';
    if position('as_render_episode' in v_def) = 0 then
        execute replace(v_def,
            $a$    for v_clip in select * from jsonb_array_elements(p_prompts -> 'clips')$a$,
            $a$    if coalesce((p_prompts ->> 'episode')::boolean, false) then
        return m417_internal.as_render_episode(p_code, p_prompts);
    end if;
    for v_clip in select * from jsonb_array_elements(p_prompts -> 'clips')$a$);
    end if;
end $do$;

-- the check of an episode knows about cuts and length
do $do$
declare v_def text;
begin
    select pg_get_functiondef(p.oid) into v_def from pg_proc p join pg_namespace n on n.oid = p.pronamespace
    where n.nspname = 'm417_internal' and p.proname = 'as_qc_prompt';
    if position('animated episode' in v_def) = 0 then
        execute replace(v_def,
            $a$    select case when p_prompts ? 'song' then$a$,
            $a$    select case when coalesce((p_prompts ->> 'episode')::boolean, false) then
        'You are the quality inspector of a cartoon channel for children. Watch this two-minute horizontal animated episode with its sound. It is made of about twelve shots joined with hard cuts, the camera angle changes between shots, the classroom is full of background classmates, quiet music plays under it and it ends with a black card that says TO BE CONTINUED. None of that is a defect.'
        || E'\nExpected, in this order:'
        || (select string_agg(E'\n' || e.ord || ') ' || e.value, '' order by e.ord)
            from jsonb_array_elements_text(p_prompts -> 'expected') with ordinality e(value, ord))
        || E'\nAnswer FAIL only if one of these is true: a whole shot is black, frozen or missing, a main character is clearly replaced by a different child, a face or body is badly deformed for more than a moment, or something is scary or unsuitable for children. Small differences in the words, voices or details are not a FAIL, list them as problems. Otherwise answer PASS.'
        || E'\nReturn exactly this JSON and nothing else: {"verdict": "PASS or FAIL", "score": 0, "heard": [""], "problems": [""]}. score is 0 to 100, heard lists the words you actually hear, in order.'
    when p_prompts ? 'song' then$a$);
    end if;
end $do$;

-- an episode may be READY without the stored copy and is then published from the render address
do $do$
declare v_def text;
begin
    select pg_get_functiondef(p.oid) into v_def from pg_proc p join pg_namespace n on n.oid = p.pronamespace
    where n.nspname = 'public' and p.proname = 'auto_shorts_tick';
    if position('render_url'' when' in v_def) = 0 and position('episode_ready' in v_def) = 0 then
        v_def := replace(v_def,
            $a$               and m417_internal.as_exists(r.code, 'final_' || left(r.data ->> 'render_id', 8) || '.mp4')$a$,
            $a$               and (m417_internal.as_exists(r.code, 'final_' || left(r.data ->> 'render_id', 8) || '.mp4')
                    or (r.spec ->> 'kind' = 'episode' and coalesce(r.data ->> 'render_url', '') like 'http%')) -- episode_ready$a$);
        v_def := replace(v_def,
            $a$'qc', v_body, 'video_url', v_base || 'auto/' || r.code || '/final_' || left(r.data ->> 'render_id', 8) || '.mp4', 'ready_at', now()));$a$,
            $a$'qc', v_body, 'video_url', case when m417_internal.as_exists(r.code, 'final_' || left(r.data ->> 'render_id', 8) || '.mp4')
                                                then v_base || 'auto/' || r.code || '/final_' || left(r.data ->> 'render_id', 8) || '.mp4'
                                                else r.data ->> 'render_url' end, 'ready_at', now()));$a$);
        execute v_def;
    end if;
end $do$;

-- 12 clips go out together and the clip scenario runs them in parallel:
-- give them time before the one resend of missing pieces (no paid doubles)
update public.auto_shorts_settings set value = '20' where key = 'step_timeout_minutes';

-- the extend chain of 019 is parked (its cron only idles)
do $do$
begin
    if exists (select 1 from pg_extension where extname = 'pg_cron') then
        execute $q$select cron.unschedule(jobid) from cron.job where jobname = 'm417-chain'$q$;
    end if;
end $do$;

commit;
