import bpy
from mathutils import Vector
def preview():
    scene=bpy.context.scene
    if not bpy.data.filepath.endswith('FishingLake_RockMeadowV4.blend'):return
    areas=[a for a in bpy.context.screen.areas if a.type=='VIEW_3D']
    if not areas:return
    v=max(areas,key=lambda a:a.width*a.height).spaces.active
    r=v.region_3d
    target=Vector((19,29,2))
    direction=target-Vector((6,25,13))
    r.view_perspective='PERSP'
    r.view_location=target
    r.view_rotation=direction.to_track_quat('-Z','Y')
    r.view_distance=direction.length
    v.lens=72
    v.overlay.show_overlays=False
    v.shading.use_scene_world_render=True
    v.shading.use_scene_lights_render=True
    scene.cycles.preview_samples=24
    scene.cycles.use_preview_denoising=True
    v.shading.type='RENDERED'
    return None
bpy.app.timers.register(preview,first_interval=1.2)
