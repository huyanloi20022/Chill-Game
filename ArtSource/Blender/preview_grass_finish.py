import bpy
def preview():
    scene=bpy.context.scene
    if not bpy.data.filepath.endswith('FishingLake_GrassFinishV4.blend'): return None
    areas=[a for a in bpy.context.screen.areas if a.type=='VIEW_3D']
    if not areas:return None
    area=max(areas,key=lambda a:a.width*a.height)
    v=area.spaces.active
    v.region_3d.view_perspective='CAMERA'
    v.region_3d.view_camera_zoom=4
    v.region_3d.view_camera_offset=(0,0)
    v.overlay.show_overlays=False
    v.shading.use_scene_world_render=True
    v.shading.use_scene_lights_render=True
    scene.cycles.use_preview_denoising=True
    scene.cycles.preview_samples=32
    v.shading.type='RENDERED'
    area.tag_redraw()
    return None
bpy.app.timers.register(preview,first_interval=1.2)
