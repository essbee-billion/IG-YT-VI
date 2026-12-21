"""Blender 4.x. A seamless four-second sculpture study. CLI chooses output and frame range."""
import bpy, math
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.engine='CYCLES'
s.cycles.samples=24
s.cycles.use_denoising=False
s.render.resolution_x,s.render.resolution_y=1920,1080
s.render.resolution_percentage=100
s.render.fps=24
s.frame_start,s.frame_end=1,96
s.render.image_settings.file_format='PNG'
s.view_settings.view_transform='AgX'
s.world=bpy.data.worlds.new('Studio')
s.world.color=(.08,.09,.12)
def aim(o,at=(0,0,1.6)):
    o.rotation_euler=(Vector(at)-o.location).to_track_quat('-Z','Y').to_euler()
def finish(rgb,metal,rough):
    o=bpy.context.object
    mat=bpy.data.materials.new('Finish')
    mat.use_nodes=True
    shader=mat.node_tree.nodes.get('Principled BSDF')
    for name,val in [('Base Color',(*rgb,1)),('Metallic',metal),('Roughness',rough)]:
        shader.inputs[name].default_value=val
    o.data.materials.append(mat)
    return o
bpy.ops.mesh.primitive_plane_add(size=200)
finish((.017,.032,.065),0,.48)
for i in range(3):
    bpy.ops.mesh.primitive_torus_add(major_segments=128,minor_segments=48,major_radius=1.53-i*.45,
        minor_radius=.145,location=(0,0,1.675))
    ring=finish((.86,.36,.085) if i==1 else (.09,.46,.55),.75 if i==1 else .12,.24)
    bpy.ops.object.shade_smooth()
    ring.rotation_euler.x=math.pi/2
    curve=ring.driver_add('rotation_euler',2)
    curve.driver.expression=f'{.22+i*.52} + {i}*2*pi*(frame-1)/96'
bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=.285,location=(0,0,1.675))
finish((.95,.72,.42),.68,.20)
bpy.ops.object.shade_smooth()
for pos,watts,size,color in [((-4,-4,6),850,4,(1,.84,.72)),((4,-2,3),240,3,(.54,.75,1)),((1,3,5),1100,3,(.72,.9,1))]:
    bpy.ops.object.light_add(type='AREA',location=pos)
    o=bpy.context.object
    o.data.energy,o.data.size,o.data.color=watts,size,color
    aim(o)
bpy.ops.object.camera_add(location=(0,-10,4))
s.camera=bpy.context.object
s.camera.data.lens=50
aim(s.camera)
