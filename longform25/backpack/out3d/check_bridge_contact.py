"""Measure the hanging bus against the deck and rail using Blender meshes."""
from pathlib import Path
import sys

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.dont_write_bytecode = True
root_dir = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(root_dir/'longform3d'),str(root_dir/'longform3d/hybrid/lib')]
import lib3d
import sets_bridge


def mesh_tree(obj, depsgraph):
    return BVHTree.FromPolygons(
        [obj.matrix_world @ vertex.co for vertex in obj.data.vertices],
        [tuple(face.vertices) for face in obj.data.polygons],
    ) if not obj.modifiers else evaluated_tree(obj, depsgraph)


def evaluated_tree(obj, depsgraph):
    evaluated = obj.evaluated_get(depsgraph)
    mesh = evaluated.to_mesh()
    try:
        return BVHTree.FromPolygons(
            [evaluated.matrix_world @ vertex.co for vertex in mesh.vertices],
            [tuple(face.vertices) for face in mesh.polygons],
        )
    finally:
        evaluated.to_mesh_clear()


for tilt in (15, 19, 20):
    lib3d.fresh()
    marks = sets_bridge.build('hanging', tilt=tilt)
    root = bpy.data.objects['School bus pivot']
    bpy.context.view_layer.update()
    depsgraph = bpy.context.evaluated_depsgraph_get()
    rail_trees = [(obj.name, mesh_tree(obj,depsgraph)) for obj in bpy.context.scene.objects
                  if obj.name.startswith(('railing','rail stanchion','bent torn railing','torn rail tip'))]
    for obj in root.children:
        if obj.type != 'MESH':
            continue
        tree = mesh_tree(obj,depsgraph)
        for name, rail in rail_trees:
            assert not tree.overlap(rail), (tilt,obj.name,name)
    tires = {'rear':[], 'front':[]}
    for obj in root.children:
        if not obj.name.startswith(('tire','inner rear tire')):
            continue
        world = [obj.matrix_world @ v.co for v in obj.data.vertices]
        axle = 'rear' if obj.location.x < 0 else 'front'
        tires[axle].append((min(p.z for p in world), min(p.y for p in world), max(p.y for p in world)))
    assert len(tires['rear']) == 4 and len(tires['front']) == 2
    top = sets_bridge.TOP
    assert all(abs(z-top)<.006 and -3.71<y<3.71 for z,_,y in tires['rear']), tires
    assert all(z<top and y>3.71 for z,y,_ in tires['front']), tires
    pad = bpy.data.objects['underside crossmember']
    tip = pad.matrix_world @ Vector((-.125,-1.23,-.08))
    assert abs(tip.z-top)<.003 and abs(tip.y-3.71)<.003, tip
    trans = root.matrix_world
    fraction = (3.71-(trans @ Vector((-6,0,sets_bridge.FLOOR))).y) / (
        (trans @ Vector((6,0,sets_bridge.FLOOR))).y-(trans @ Vector((-6,0,sets_bridge.FLOOR))).y)
    assert .55 <= fraction <= .60, fraction
    print(f'{tilt} degrees: {fraction:.1%} on deck, rear tires grounded, no rail overlap, pad at lip')
