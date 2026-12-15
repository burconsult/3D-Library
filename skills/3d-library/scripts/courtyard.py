"""Generate an original GI comparison in background Blender. See the hybrid GI guide."""
import argparse
from math import cos, pi, sin
from pathlib import Path
import sys

import bpy
from mathutils import Vector


def material(name, rgb, roughness=.64, metal=0):
    mat = bpy.data.materials.new(name)
    if not mat.node_tree:
        mat.use_nodes = True
    inputs = mat.node_tree.nodes.get("Principled BSDF").inputs
    inputs["Base Color"].default_value = (*rgb, 1)
    inputs["Roughness"].default_value = roughness
    inputs["Metallic"].default_value = metal
    return mat


def mesh(name, mat, points, faces, bevel=0):
    data = bpy.data.meshes.new(name)
    data.from_pydata(points, [], faces)
    if data.validate():
        raise ValueError(f"Invalid mesh for {name}")
    data.update()
    obj = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(obj)
    obj.data.materials.append(mat)
    if bevel:
        edge = obj.modifiers.new("Edge radius", 'BEVEL')
        edge.width, edge.segments = bevel, 3
        edge.harden_normals = True
    return obj


def boxes(name, mat, parts, bevel=.01):
    points, faces = [], []
    for (x, y, z), (w, d, h) in parts:
        first = len(points)
        for k in (-1, 1):
            for i, j in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
                points.append((x+i*w/2, y+j*d/2, z+k*h/2))
        for q in [(3,2,1,0), (4,5,6,7), (0,1,5,4), (1,2,6,5), (2,3,7,6), (3,0,4,7)]:
            faces.append(tuple(first + i for i in q))
    return mesh(name, mat, points, faces, bevel)


def arch(x, wall):
    # Closed spandrel above a semicircle. Profile runs from right to left.
    vertices, faces = [], []
    segments = 48
    for step in range(segments+1):
        a = step*pi/segments
        for y, z in [(2.75, 2.28+1.19*sin(a)), (3.25, 2.28+1.19*sin(a)),
                     (3.25, 4.6), (2.75, 4.6)]:
            vertices.append((x+1.19*cos(a), y, z))
    for i in range(segments):
        for j in range(4):
            p, q = 4*i+j, 4*i+(j+1)%4
            faces.append((p, q, q+4, p+4))
    faces.extend([(3,2,1,0), tuple(range(4*segments, 4*segments+4))])
    # The first profile's outward normal points along +X.
    mesh("Vault", wall, vertices, [f[::-1] for f in faces])


def vessel(name, mat, origin, profile, lobes=0):
    # Revolve a radial section including its inside wall, lip and base.
    count = 192
    verts, faces = [], []
    for j, (radius, height) in enumerate(profile):
        for i in range(count):
            a = 2*pi*i/count
            r = radius*(1+.018*cos(lobes*a)) if lobes else radius
            verts.append((r*cos(a), r*sin(a), height))
            if j:
                p, q = (j-1)*count+i, (j-1)*count+(i+1)%count
                faces.append((p, q, q+count, p+count))
    faces.extend([tuple(reversed(range(count))), tuple(range(len(verts)-count, len(verts)))])
    obj = mesh(name, mat, verts, faces)
    obj.location = origin
    for poly in obj.data.polygons:
        poly.use_smooth = len(poly.vertices) == 4


def build():
    wall = material("Chalk plaster", (.73, .66, .52))
    clay = material("Burnt sienna", (.52, .144, .063))
    tile = material("Sealed cotto", (.44, .155, .074), .36)
    stone = material("Limestone", (.67, .53, .36))
    oak = material("Oiled oak", (.18, .058, .019), .4)
    ink = material("Ink glaze", (.017, .14, .16), .18)
    jade = material("Celadon", (.087, .34, .28), .22)
    brass = material("Satin brass", (.8, .42, .1), .32, 1)
    boxes("Shell", wall, [((4.6, -1.8, 2.3), (.2, 10, 4.6)),
                           ((-4.6, .25, 2.3), (.2, 5.9, 4.6))]
          + [((0, -1.75, 4.7), (9.4, 10, .2)), ((-3.65, -6.8, 2.3), (1.7, .2, 4.6)),
             ((2.25, -6.8, 2.3), (4.5, .2, 4.6))])
    boxes("Arcade", wall, [((x, 3, 2.3), (.62, .5, 4.6)) for x in (-4.5,-1.5,1.5,4.5)], 0)
    for x in (-3, 0, 3):
        arch(x, wall)
    boxes("Plinth trim", stone, [((x, 3, .14), (.72, .61, .28)) for x in (-4.5,-1.5,1.5,4.5)])
    boxes("Court", clay, [((0, 7, -.132), (30, 31, .21)), ((0, 10, .52), (25, .3, 1.14))])
    boxes("Outer wall", stone, [((x, 10, .55), (.35, .45, 1.26)) for x in range(-12,13,3)]
          + [((0,10,1.13),(25,.4,.08))])
    boxes("Cornice", stone, [((0, 2.73, 3.74), (9,.16,.086)),
                              ((0, 2.75, 3.65), (9,.08,.05))])
    boxes("Imposts", stone, [((x, 3, 2.23), (.75,.64,.10)) for x in (-4.5,-1.5,1.5,4.5)])
    boxes("Pavers", tile, [((x*.6+.3, y*.6+.3, -.015), (.595,.595,.03))
                           for x in range(-8,8) for y in range(-11,13)], .002)
    boxes("Bench", oak, [((-4+i*.087, -.4, .44), (.075, 4.4, .085)) for i in range(6)]
          + [((-3.78,y,.2),(.48,.14,.40)) for y in (-2,1.2)])
    boxes("Dais", stone, [((.08,.4,.37), (2.46,1.15,.62))], .025)
    boxes("Foot", oak, [((.08,.4,.03), (2.34,1.03,.06))])
    boxes("Rim", brass, [((.08,.4,.694), (2.4,1.1,.028))], .009)
    vessel("Fluted jar", ink, (-.665,.35,.708),
           [(.24,0), (.25,.04), (.26,.11), (.34,.22), (.408,.43), (.42,.61),
            (.396,.76), (.31,.90), (.19,.99), (.15,1.06), (.15,1.25), (.17,1.27),
            (.17,1.30), (.135,1.30), (.12,1.22), (.12,1.07), (.16,.96), (.27,.84),
            (.37,.61), (.36,.43), (.2,.09)], 32)
    vessel("Bowl", jade, (.73,.44,.708),
           [(.15,0), (.15,.045), (.23,.075), (.34,.15), (.4,.25), (.44,.38),
            (.414,.39), (.37,.26), (.31,.18), (.20,.11), (.12,.09)])
    boxes("Rafters", oak, [((0, y, 4.47), (9,.15,.25)) for y in (-4,-2,0,2)])
    boxes("Shutters", oak, [((1.96+i*.138,2.97,1.1),(.067,.15,2.2)) for i in range(16)]
          + [((3,3,2.24),(2.38,.15,.08))])


def main():
    if not bpy.app.background or bpy.data.filepath:
        raise SystemExit("Use a fresh background process with factory startup and no input file")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="A new output directory")
    parser.add_argument("--samples", type=int, default=32)
    parser.add_argument("--width", type=int, default=960)
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    if args.width < 64 or args.samples < 1:
        parser.error("Use at least 64 pixels and one sample")
    dest = args.directory.resolve()
    dest.mkdir(exist_ok=False)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.seed = 38
    scene.cycles.samples = args.samples
    scene.cycles.use_adaptive_sampling = False
    scene.cycles.use_denoising = True
    scene.render.resolution_percentage = 100
    scene.render.resolution_x = args.width
    scene.render.resolution_y = round(args.width*2/3)
    scene.render.image_settings.file_format = 'PNG'
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.exposure = .25
    scene.view_settings.look = "AgX - Medium High Contrast"
    scene.world = bpy.data.worlds.new("Cool overcast fill")
    if not scene.world.node_tree:
        scene.world.use_nodes = True
    bg = scene.world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (.51,.76,1,1)
    bg.inputs["Strength"].default_value = 1.5
    build()
    bpy.ops.object.light_add(type='SUN', location=(-2, 5, 5))
    sun = bpy.context.object
    sun.rotation_euler = Vector((.74,-1,-.65)).to_track_quat('-Z','Y').to_euler()
    sun.data.energy, sun.data.angle, sun.data.color = 8, .032, (1,.79,.55)
    bpy.ops.object.camera_add(location=(4.04,-5.30,1.8))
    cam = scene.camera = bpy.context.object
    cam.rotation_euler = (Vector((-.05,.82,1.64))-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.lens = 37
    for bounces, label in [(0, "direct"), (4, "bounce")]:
        scene.cycles.max_bounces = bounces
        scene.render.filepath = str(dest / f"{label}.png")
        bpy.ops.render.render(write_still=True)
    scene.render.filepath = "//preview.png"
    bpy.ops.wm.save_as_mainfile(filepath=str(dest / "courtyard.blend"))
    status = bpy.ops.export_scene.gltf(filepath=str(dest / "courtyard.glb"), export_format='GLB',
                                       export_apply=True, export_cameras=True, export_lights=True)
    if 'FINISHED' not in status:
        raise RuntimeError(f"glTF export failed: {status}")


if __name__ == "__main__":
    main()
