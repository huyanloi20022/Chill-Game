import bpy as b
s=b.context.scene
print(s.name,s.camera.name,s.render.engine,s.unit_settings.system,s.frame_start,s.frame_end,s.view_settings.view_transform,s.view_settings.exposure,s.cycles.preview_samples,s.cycles.use_preview_denoising)
for o in s.objects:
 if o.type=='LIGHT':print(o.name,o.data.type,o.data.energy,list(o.data.color),list(o.rotation_euler),getattr(o.data,'angle',0))
for n in s.world.node_tree.nodes:print(n.name,[(i.name,str(i.default_value) if i.type=='VALUE' else list(i.default_value) if i.type=='RGBA' else '-') for i in n.inputs],getattr(n,'image',None))
