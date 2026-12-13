"""Shared metre-scale primitives for the hybrid sets."""
import math
import bpy
import lib3d as L
from mathutils import Vector


def box(name, size, point, color, bevel=.025):
    x, y, z = (value / 2 for value in size)
    verts = [(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),
             (-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]
    faces = [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.materials.append(L.mat(color,.75))
    obj = bpy.data.objects.new(name,mesh)
    bpy.context.scene.collection.objects.link(obj)
    obj.location = point
    if bevel:
        edge = obj.modifiers.new('Rounded edges','BEVEL')
        edge.width, edge.segments = bevel, 3
    return obj


def area(name, point, aim, watts, color, size):
    data = bpy.data.lights.new(name, 'AREA')
    data.energy, data.color, data.size = watts, color, size
    obj = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(obj)
    obj.location = point
    obj.rotation_euler = (Vector(aim) - obj.location).to_track_quat('-Z', 'Y').to_euler()
    return obj


def beam(name, start, end, width, depth, color):
    a, b = Vector(start), Vector(end)
    obj = box(name, (width, depth, (b-a).length), (a+b)/2, color, .008)
    obj.rotation_euler = (b-a).to_track_quat('Z', 'Y').to_euler()
    return obj


def label(body, point, size, color='342c36', rot=(math.pi/2, 0, 0)):
    return L.text3d(str(body), point, size, L.mat(color, .8), rot, extrude=0)
