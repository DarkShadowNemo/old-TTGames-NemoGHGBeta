import bpy
from struct import unpack, pack
import mathutils
import math
import numpy as np

def ghg_skinned_0x030200010380XX6D_STRIPLISTINFO(f, filepath):
    if len(bpy.data.images) == 0:

        try:
            img1 = bpy.data.images.get("Render Result")
            img2 = bpy.data.images.get("Viewer Node")
            bpy.data.images.remove(img1)
            bpy.data.images.remove(img2)
        except:
            TypeError
        ob = bpy.context.object
        byte1=0
        verts=[]
        for pbone in ob.pose.bones:
            byte1+=16
        for msh in bpy.data.meshes:
            for v in msh.vertices:
                verts.append(v.co.copy())

        minx = min(v.x for v in verts)
        miny = min(v.y for v in verts)
        minz = min(v.z for v in verts)

        maxx = min(v.x for v in verts)
        maxy = min(v.y for v in verts)
        maxz = min(v.z for v in verts)

        cx = (minx + maxx) / 2
        cy = (miny + maxy) / 2
        cz = (minz + maxz) / 2

        radius = math.sqrt((maxx - cx)**2+(maxy - cy)**2 + (maxz - cz)**2)

        FileSize = 0
        FileSize2 = 0
        FileSize3 = 0
        FileSize4 = 0
        FileSize5 = 0
        FileSize6 = 0
        FileSize7 = 0
        FileSize8 = 0
        FileSize9 = 0
        FileSize10 = 0
        FileSize10a = 0
        FileSize11 = 0
        positions1=[]
        positions2=[]
        FileSize12 = 0
        FileSize13 = 0
        FileSize14 = 0
        FileSize15 = 0
        FileSize16 = 0
        FileSize17 = 0
        FileSize18 = 0
        FileSize19 = 0
        FileSize20 = 0
        FileSize21 = 0
        FileSize22 = 0
        FileSize23 = 0
        FileSize24 = 0
        FileSize25 = 0
        FileSize26 = 0
        FileSize27 = 0
        FileSize28 = 0
        texmatsize1 = 0
        eof                 = f.write(pack("<I", FileSize))
        reserved            = f.write(pack("<I", 0)) # always 0, changing it wont launch
        texturecount        = f.write(pack("<I", 0))
        textureentrysize1   = f.write(pack("<I", 0))
        materialcount       = f.write(pack("<I", len(bpy.data.meshes)))
        materialentrysize1  = f.write(pack("<I", 144))
        if len(bpy.data.armatures) == 0:
            if len(ob.pose.bones) == 0:
                bonecount = f.write(pack("<I", 1))
        elif len(bpy.data.armatures) == 1:
            if len(ob.pose.bones) != 0:
                bonecount = f.write(pack("<I", len(ob.pose.bones)))
        elif len(bpy.data.armatures) != 0:
            if len(ob.pose.bones) != 0:
                bonecount = f.write(pack("<I", 1))

        objectbonematrixsize1 = f.write(pack("<I", FileSize3))
        cachedbonematrixsize2 = f.write(pack("<I", FileSize4)) # 2nd matrix does not do anything ingame
        bonematrixsize3       = f.write(pack("<I", FileSize5))
        boneindextable        = f.write(pack("<I", 0))
        boneindextablesize1   = f.write(pack("<I", FileSize6))
        namedtableentrysize1  = f.write(pack("<I", FileSize7))
        namedtablelength1     = f.write(pack("<I", byte1+16))
        count1                = f.write(pack("<I", 0)) # does not do anything, so leave it blank, empties
        countsize1            = f.write(pack("<I", 0))
        count2                = f.write(pack("<I", 0)) # does not do anything, so leave it blank, empties
        countsize2            = f.write(pack("<I", 0))
        defaultlayercount1    = f.write(pack("<I", 1)) # set it to always 1
        defaultlayerentrysize = f.write(pack("<I", FileSize8))
        vertexreference1      = f.write(pack("<I", 0)) # set it to, vertex reference
        f.write(pack("<11f", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0))
        #f.write(pack("<11f", radius, 0, minx, minz, miny, maxx, maxz, maxy, cx, cz, cy))
        f.write(pack("<I", 0))
        f.write(pack("<f", 1))
        uvanimcount     = f.write(pack("<I", 0))
        uvanimFileSize  = f.write(pack("<I", 0))

        test7=0
        test2=0
        test3=0
        test4=0
        size1=0

        size1a=0

        for i, msh in enumerate(bpy.data.meshes):
            f.write(pack("<I", size1+144+16+test2))
            test2+=464
            
        pad_len = f.tell() % 16
        if pad_len > 0:
            f.write(b"\0" * (16-pad_len))
            size2 = f.seek(size1,1)
            f.seek(0)
            f.seek(144,1)
            for i, msh in enumerate(bpy.data.meshes):
                f.write(pack("<I", size2+test3))
                test3+=464
                
            pad_len77 = f.tell() % 16
            if pad_len77 > 0:
                f.write(b"\0" * (16-pad_len77))

        matID=1
        for i, mat in enumerate(bpy.data.meshes):
            for i in range(364):
                f.write(pack("B", 0))
            f.write(pack("<f", 0.418045550584793))
            f.write(pack("<I", 19))
            for i in range(12):
                f.write(pack("B", 0))
            f.write(pack("<f", 0.5))
            f.write(pack("<f", 0.5))
            f.write(pack("<f", 0.5))
            for i in range(20):
                f.write(pack("B", 0))
            f.write(pack("<f", 0.991739988327026))
            f.write(pack("<I", 0))
            f.write(pack("<I", matID))
            f.write(pack("B", 0xA6))
            f.write(pack("B", 255))
            f.write(pack("B", 0))
            f.write(pack("B", 0))

            f.write(pack("<I", 0))
            f.write(pack("<I", 0))
            f.write(pack("<I", 0))
            f.write(pack("<I", 0))
            f.write(pack("<I", 0))
            f.write(pack("<I", 0))
            f.write(pack("B", 0))
            f.write(pack("B", 0))
            f.write(pack("B", 0))
            f.write(pack("B", 0xFF))
            f.write(pack("B", 0))
            f.write(pack("B", 0))
            f.write(pack("B", 0))
            f.write(pack("B", 0))

            matID+=1

        namedt = f.seek(FileSize7,1)

        for pbone in ob.pose.bones:
            f.write(bytes(pbone.name, "utf-8"))
            f.write(pack("B", 0))

            pad_len2 = f.tell() % 16
            if pad_len2 > 0:
                f.write(b"\0" * (16-pad_len2))

        if len(pbone.name) >= 16:
            raise Exception("must be length 16 name bones")

        f.write(bytes("defaultLayer\x00\x00\x00\x00", "utf-8"))

        rotm1 = f.seek(FileSize3,1)
        characternamelength = 0
        for pbone in ob.pose.bones:
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<I", 144+464*len(bpy.data.meshes)+characternamelength+16))
            f.write(pack("b", ob.data.bones.find(pbone.parent.name) if pbone.parent is not None else -1))
            f.write(pack("<I", 1))
            for i in range(11):
                f.write(pack("B", 0))
            characternamelength+=16
        for pbone in ob.pose.bones:
            f.seek(-96,1)
        f.seek(96,1)
        for pbone in ob.pose.bones[1:]:
            if ob.type == "ARMATURE":
                
                matrix = ob.matrix_world.to_3x3()
                np_matrix = np.array(matrix)
                if ob.rotation_euler[0] != 0 or ob.rotation_euler[1] != 0 or ob.rotation_euler[2] != 0 or ob.scale[0] != 1 or ob.scale[1] != 1 or ob.scale[2] != 1:
                    f.write(pack("<fff", *np_matrix[0]))
                    f.write(pack("<f", 0))
                    f.write(pack("<fff", *np_matrix[2]))
                    f.write(pack("<f", 0))
                    f.write(pack("<fff", *np_matrix[1]))
                    f.write(pack("<f", 0))
                    f.write(pack("<f", 0))
                    f.write(pack("<f", 0))
                    f.write(pack("<f", 0))
                    f.write(pack("<f", 1))
                    f.seek(32,1)
                elif ob.rotation_euler[0] == 0 and ob.rotation_euler[1] == 0 and ob.rotation_euler[2] == 0 and ob.scale[0] == 1 and ob.scale[1] == 1 and ob.scale[2] == 1:
                    f.write(pack("<fff", *np_matrix[0]))
                    f.write(pack("<f", 0))
                    f.write(pack("<fff", *np_matrix[1]))
                    f.write(pack("<f", 0))
                    f.write(pack("<fff", *np_matrix[2]))
                    f.write(pack("<f", 0))
                    f.write(pack("<f", 0))
                    f.write(pack("<f", 0))
                    f.write(pack("<f", 0))
                    f.write(pack("<f", 1))
                    f.seek(32,1)

        sclm1 = f.seek(FileSize4,1)
        for pbone in ob.pose.bones:
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 1))

        
            
        posm1 = f.seek(FileSize5,1)
        
        for pbone in ob.pose.bones:
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", -pbone.head.x))
            f.write(pack("<f", -pbone.head.z))
            f.write(pack("<f", -pbone.head.y))
            f.write(pack("<f", 1))
            
        msh1s = f.seek(FileSize6,1)
            
        msh2s = f.seek(FileSize8,1)

        f.write(pack("<I", FileSize9))
        f.write(pack("<I", 0))
        f.write(pack("<I", FileSize10))
        f.write(pack("<I", FileSize11))
        f.write(pack("<I", 0))
        f.write(bytes("defaultLayer\x00\x00\x00\x00", "utf-8"))
        for i in range(20):
            f.write(pack("B", 0))
        dsize1 = f.seek(FileSize9,1)
        dsize2 = f.seek(FileSize10,1)
        dsize3 = f.seek(FileSize11,1)
        f.seek(-56,1)
        f.write(pack("<I", dsize1-36))
        f.seek(4,1)
        f.write(pack("<I", dsize2))
        f.write(pack("<I", dsize3-20))
        f.seek(40,1)
        f.write(pack("<I", 0))
        f.write(pack("<I", 0))
        f.write(pack("<I", 0))
        f.write(pack("<I", FileSize12))
        dsize4 = f.seek(FileSize12,1)
        f.seek(-4,1)
        f.write(pack("<I", dsize4+80-4))
        f.write(pack("<I", 0))
        for i in range(72):
            f.write(pack("B", 0))

        modelID=0
        bonep=0
        byteA1=24

        for i, mm_mat in enumerate(bpy.data.meshes):
            if len(mm_mat.vertices) == 3:
                f.write(pack("<I", FileSize13))
                dsize5 = f.seek(FileSize13,1)
                f.seek(-4,1)
                f.write(pack("<I", dsize5-4+380))
                f.write(pack("<I", modelID))
                f.write(pack("<I", 0))
                f.write(pack("<I", FileSize14))
                dsize6 = f.seek(FileSize14,1)
                f.seek(-4,1)
                f.write(pack("<I", dsize6+12))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))

                f.write(pack("<I", 268894208))
                f.write(pack("<I", 0))
                f.write(pack("<I", 16777480))
                f.write(pack("<I", 0))

                f.write(pack("<I", 805830660))
                f.write(pack("<I", 0))
                f.write(pack(">I", 16))
                f.write(pack("B", 24))
                f.write(pack("B", 0))
                f.write(pack("B", 4))
                f.write(pack("B", 0x6C))
                
                f.write(pack("<I", 805830660))
                f.write(pack("<I", 0))
                f.write(pack(">I", 16))
                f.write(pack("B", 25))
                f.write(pack("B", 0))
                f.write(pack("B", 4))
                f.write(pack("B", 0x6C))
                
                f.write(pack("<I", 805830660))
                f.write(pack("<I", 0))
                f.write(pack(">I", 16))
                f.write(pack("B", 26))
                f.write(pack("B", 0))
                f.write(pack("B", 4))
                f.write(pack("B", 0x6C))
                
                f.write(pack("<I", 805830660))
                f.write(pack("<I", 0))
                f.write(pack(">I", 16))
                f.write(pack("B", 27))
                f.write(pack("B", 0))
                f.write(pack("B", 4))
                f.write(pack("B", 0x6C))

                f.write(pack(">I", 80))
                f.write(pack("<I", 112))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack(">I", 96))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))

                f.write(pack("<H", 14))
                f.write(pack("B", 6))
                f.write(pack("B", 96))
                f.write(pack("<I", 0))
                f.write(pack("<I", 16777473))
                f.write(pack("<I", 0))
                f.write(pack("<I", 1812037842))
                f.write(pack("B", 3))
                f.write(pack("B", 128))
                f.write(pack("<I", 0))
                f.write(pack("<H", 12290))
                f.write(pack("<I", 1298))
                f.write(pack("<I", 0))
                f.write(pack("<I", 1828814850))
                f.write(pack("<H", 9))
                f.write(pack("<H", 6))
                f.write(pack("<H", 3))
                f.write(pack("<H", 0))

                f.write(pack("B", 3))
                f.write(pack("B", 2))
                f.write(pack("B", 0))
                f.write(pack("B", 1))
                f.write(pack("B", 3))
                f.write(pack("B", 128))
                f.write(pack("B", len(mm_mat.vertices)*2))
                f.write(pack("B", 109))
                for v in mm_mat.vertices:
                    f.write(pack("<h", int(v.co.x*4096)))
                    f.write(pack("<h", int(v.co.z*4096)))
                    f.write(pack("<h", int(v.co.y*4096)))
                    f.write(pack("<h", int(v.normal.z*4096)))
                    f.write(pack("<h", int(0)))
                    f.write(pack("<h", int(0)))
                    f.write(pack("<h", int(0)))
                    f.write(pack("<h", int(0)))
                f.write(pack("<I", 16777475))
                f.write(pack("<I", 83886081))
                f.write(pack("<I", 805306368))
                f.write(pack("<f", 65536))
                f.write(pack("<f", 65536))
                f.write(pack("<f", 65536))
                f.write(pack("<f", 65536))
                f.write(pack("B", 5))
                f.write(pack("B", 0xC0))
                f.write(pack("B", 3))
                f.write(pack("B", 110))

                f.write(pack("B", 255))
                f.write(pack("B", 255))
                f.write(pack("B", 255))
                f.write(pack("B", 0))

                f.write(pack("B", 255))
                f.write(pack("B", 255))
                f.write(pack("B", 255))
                f.write(pack("B", 0))

                f.write(pack("B", 255))
                f.write(pack("B", 255))
                f.write(pack("B", 255))
                f.write(pack("B", 0))

                f.write(pack("<I", 16777473))

                f.write(pack("<I", 83886080))

                f.write(pack("<I", 83886081))

                f.write(pack("<I", 805306368))
                f.write(pack("<f", 1.00389099121094))
                f.write(pack("<f", 1.00389099121094))
                f.write(pack("<f", 1.00389099121094))
                f.write(pack("<f", 1.00389099121094))

                f.write(pack("B", 0x83))
                f.write(pack("B", 0xC0))
                f.write(pack("B", 1))
                f.write(pack("B", 110))
                f.write(pack("B", 9))

                f.write(pack("B", 0))
                f.write(pack("B", 3))
                f.write(pack("B", 6))
                f.write(pack("<I", 83886080))
                f.write(pack("<I", 16777473))
                f.write(pack("<I", 318767104))
                f.write(pack("<I", 1342177282))
                f.write(pack("<I", 32769))
                f.write(pack("<I", 268582912))
                f.write(pack("<I", 2))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack("<I", 335545102))
            elif len(mm_mat.vertices) == 4:
                f.write(pack("<I", FileSize15))
                dsize7 = f.seek(FileSize15,1)
                f.seek(-4,1)
                f.write(pack("<I", dsize7-4+396))
                f.write(pack("<I", modelID))
                f.write(pack("<I", 0))
                f.write(pack("<I", FileSize16))
                dsize8 = f.seek(FileSize16,1)
                f.seek(-4,1)
                f.write(pack("<I", dsize8+12))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))

                f.write(pack("<I", 268894208))
                f.write(pack("<I", 0))
                f.write(pack("<I", 16777480))
                f.write(pack("<I", 0))

                f.write(pack("<I", 805830660))
                f.write(pack("<I", 0))
                f.write(pack(">I", 16))
                f.write(pack("B", 24))
                f.write(pack("B", 0))
                f.write(pack("B", 4))
                f.write(pack("B", 0x6C))
                
                f.write(pack("<I", 805830660))
                f.write(pack("<I", 0))
                f.write(pack(">I", 16))
                f.write(pack("B", 25))
                f.write(pack("B", 0))
                f.write(pack("B", 4))
                f.write(pack("B", 0x6C))
                
                f.write(pack("<I", 805830660))
                f.write(pack("<I", 0))
                f.write(pack(">I", 16))
                f.write(pack("B", 26))
                f.write(pack("B", 0))
                f.write(pack("B", 4))
                f.write(pack("B", 0x6C))
                
                f.write(pack("<I", 805830660))
                f.write(pack("<I", 0))
                f.write(pack(">I", 16))
                f.write(pack("B", 27))
                f.write(pack("B", 0))
                f.write(pack("B", 4))
                f.write(pack("B", 0x6C))

                f.write(pack(">I", 80))
                f.write(pack("<I", 112))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack(">I", 96))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))

                f.write(pack("<H", 15))
                f.write(pack("B", 6))
                f.write(pack("B", 96))
                f.write(pack("<I", 0))
                f.write(pack("<I", 16777473))
                f.write(pack("<I", 0))
                f.write(pack("<I", 1812037842))
                f.write(pack("B", 4))
                f.write(pack("B", 128))
                f.write(pack("<I", 0))
                f.write(pack("<H", 12290))
                f.write(pack("<I", 1298))
                f.write(pack("<I", 0))
                f.write(pack("<I", 1828814850))
                f.write(pack("<H", 12))
                f.write(pack("<H", 6))
                f.write(pack("<H", 6))
                f.write(pack("<H", 0))

                f.write(pack("B", 3))
                f.write(pack("B", 2))
                f.write(pack("B", 0))
                f.write(pack("B", 1))
                f.write(pack("B", 3))
                f.write(pack("B", 128))
                f.write(pack("B", len(mm_mat.vertices)*2))
                f.write(pack("B", 109))
                for v in mm_mat.vertices:
                    f.write(pack("<h", int(v.co.x*4096)))
                    f.write(pack("<h", int(v.co.z*4096)))
                    f.write(pack("<h", int(v.co.y*4096)))
                    f.write(pack("<h", int(v.normal.z*4096)))
                    f.write(pack("<h", int(0)))
                    f.write(pack("<h", int(0)))
                    f.write(pack("<h", int(0)))
                    f.write(pack("<h", int(0)))
                f.write(pack("<I", 16777475))
                f.write(pack("<I", 83886081))
                f.write(pack("<I", 805306368))
                f.write(pack("<f", 65536))
                f.write(pack("<f", 65536))
                f.write(pack("<f", 65536))
                f.write(pack("<f", 65536))
                f.write(pack("B", 5))
                f.write(pack("B", 0xC0))
                f.write(pack("B", 4))
                f.write(pack("B", 110))

                f.write(pack("B", 255))
                f.write(pack("B", 255))
                f.write(pack("B", 255))
                f.write(pack("B", 0))

                f.write(pack("B", 255))
                f.write(pack("B", 255))
                f.write(pack("B", 255))
                f.write(pack("B", 0))

                f.write(pack("B", 255))
                f.write(pack("B", 255))
                f.write(pack("B", 255))
                f.write(pack("B", 0))

                f.write(pack("B", 255))
                f.write(pack("B", 255))
                f.write(pack("B", 255))
                f.write(pack("B", 0))

                f.write(pack("<I", 16777473))

                f.write(pack("<I", 83886080))

                f.write(pack("<I", 83886081))

                f.write(pack("<I", 805306368))
                f.write(pack("<f", 1.00389099121094))
                f.write(pack("<f", 1.00389099121094))
                f.write(pack("<f", 1.00389099121094))
                f.write(pack("<f", 1.00389099121094))

                f.write(pack("B", 0x83))
                f.write(pack("B", 0xC0))
                f.write(pack("B", 2))
                f.write(pack("B", 110))
                f.write(pack("B", 9))
                faces1=[]
                for facs in mm_mat.polygons:
                    a=facs.vertices[0]*3
                    b=facs.vertices[1]*3
                    c=facs.vertices[2]*3
                    faces1.append([a,b,c])
                f.write(pack("B", 0))
                f.write(pack("B", 3))
                f.write(pack("B", 6))
                f.write(pack("B", 9))
                f.write(pack("B", 0x64))
                f.write(pack("B", 0x64))
                f.write(pack("B", 0x64))
                f.write(pack("<I", 83886080))
                f.write(pack("<I", 1342177282))
                f.write(pack("<I", 32769))
                f.write(pack("<I", 268582912))
                f.write(pack("<I", 2))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack("<I", 335545102))
            modelID+=1

        if len(mm_mat.vertices) == 3:
            f.seek(-380,1)
            f.write(pack("<I", 0))
            f.seek(-4,1)
            f.seek(380,1)
            if len(mm_mat.vertices) == 4:
                f.seek(-396,1)
                f.write(pack("<I", 0))
                f.seek(-4,1)
                f.seek(396,1)
        elif len(mm_mat.vertices) == 4:
            f.seek(-396,1)
            f.write(pack("<I", 0))
            f.seek(-4,1)
            f.seek(396,1)

        f.seek(0)
        f.seek(44,1)
        f.write(pack("<I", msh1s))
        
        f.seek(0)
        f.seek(76,1)
        f.write(pack("<I", msh2s))
        
        
        
        
        f.seek(0)
        f.seek(36,1)
        f.write(pack("<I", posm1))
            
        f.seek(0)
        f.seek(32,1)
        f.write(pack("<I", sclm1))
        f.seek(0)
        f.seek(28,1)
        f.write(pack("<I", rotm1))
        f.seek(0)
        f.seek(48,1)
        f.write(pack("<I", namedt))

        f.seek(0)
        size2 = f.seek(FileSize,2)
        f.seek(0)
        f.write(pack("<I", size2))
        f.seek(0)
                    
                        
        
    elif len(bpy.data.images) != 0:
        ob = bpy.context.object
        byte1=0
        verts=[]
        for pbone in ob.pose.bones:
            byte1+=64
        for msh in bpy.data.meshes:
            for v in msh.vertices:
                verts.append(v.co.copy())

        minx = min(v.x for v in verts)
        miny = min(v.y for v in verts)
        minz = min(v.z for v in verts)

        maxx = min(v.x for v in verts)
        maxy = min(v.y for v in verts)
        maxz = min(v.z for v in verts)

        cx = (minx + maxx) / 2
        cy = (miny + maxy) / 2
        cz = (minz + maxz) / 2

        radius = math.sqrt((maxx - cx)**2+(maxy - cy)**2 + (maxz - cz)**2)
        FileSize = 0
        FileSize2 = 0
        FileSize3 = 0
        FileSize4 = 0
        FileSize5 = 0
        FileSize6 = 0
        FileSize7 = 0
        FileSize8 = 0
        FileSize9 = 0
        FileSize10 = 0
        FileSize10a = 0
        FileSize11 = 0
        positions1=[]
        positions2=[]
        FileSize12 = 0
        FileSize13 = 0
        FileSize14 = 0
        FileSize15 = 0
        FileSize16 = 0
        FileSize17 = 0
        FileSize18 = 0
        FileSize19 = 0
        FileSize20 = 0
        FileSize21 = 0
        FileSize22 = 0
        FileSize23 = 0
        FileSize24 = 0
        FileSize25 = 0
        FileSize26 = 0
        FileSize27 = 0
        FileSize28 = 0
        texmatsize1 = 0
        uvanimFileSize = 0
        eof                 = f.write(pack("<I", FileSize))
        reserved            = f.write(pack("<I", 0)) # always 0, changing it wont launch
        texturecount        = f.write(pack("<I", len(bpy.data.images)))
        textureentrysize1   = f.write(pack("<I", 144))
        materialcount       = f.write(pack("<I", len(bpy.data.meshes)))
        materialentrysize1  = f.write(pack("<I", texmatsize1))
        if len(bpy.data.armatures) == 0:
            if len(ob.pose.bones) == 0:
                bonecount = f.write(pack("<I", 1))
        elif len(bpy.data.armatures) == 1:
            if len(ob.pose.bones) != 0:
                bonecount = f.write(pack("<I", len(ob.pose.bones)))
        elif len(bpy.data.armatures) != 0:
            if len(ob.pose.bones) != 0:
                bonecount = f.write(pack("<I", 1))
        objectbonematrixsize1 = f.write(pack("<I", FileSize3))
        cachedbonematrixsize2 = f.write(pack("<I", FileSize4)) # 2nd matrix does not do anything ingame
        bonematrixsize3       = f.write(pack("<I", FileSize5))
        boneindextable        = f.write(pack("<I", 0))
        boneindextablesize1   = f.write(pack("<I", FileSize6))
        namedtableentrysize1  = f.write(pack("<I", FileSize7))
        namedtablelength1     = f.write(pack("<I", byte1+64))
        count1                = f.write(pack("<I", 0)) # does not do anything, so leave it blank, empties
        countsize1            = f.write(pack("<I", 0))
        count2                = f.write(pack("<I", 0)) # does not do anything, so leave it blank, empties
        countsize2            = f.write(pack("<I", 0))
        defaultlayercount1    = f.write(pack("<I", 1)) # set it to always 1
        defaultlayerentrysize = f.write(pack("<I", FileSize8))
        vertexreference1      = f.write(pack("<I", 0)) # set it to, vertex reference
        
        f.write(pack("<11f", radius, 0, minx, minz, miny, maxx, maxz, maxy, cx, cz, cy))
        f.write(pack("<I", 0))
        f.write(pack("<f", 1))
        f.write(pack("<2I", 0,0))
        uvanimdata = []
        try:
            img1 = bpy.data.images.get("Render Result")
            img2 = bpy.data.images.get("Viewer Node")
            bpy.data.images.remove(img1)
            bpy.data.images.remove(img2)
        except:
            TypeError
        for mat in bpy.data.materials:
            if mat.node_tree is not None:
                texcoords  = [n for n in mat.node_tree.nodes if n.bl_idname == "ShaderNodeTexCoord"]
                mappingcoords  = [n for n in mat.node_tree.nodes if n.bl_idname == "ShaderNodeMapping"]
            if len(bpy.data.materials) == len(bpy.data.images) == len(texcoords) == len(mappingcoords):
                for texcoord, mapping in zip(texcoords, mappingcoords):
                    uvanimdata.append((mat, texcoord, mapping))
                if len(uvanimdata) != 0:
                    f.seek(-8,1)
                    f.write(pack("<2I", len(uvanimdata), uvanimFileSize))

        test7=0
        test2=0
        test3=0
        test4=0
        size1=0
        texsize1=0
        textest2=0
        typepads=0
        test2a=0
        size1a=0
        for i, img in enumerate(bpy.data.images):
            f.write(pack("<I", texsize1+144+16+textest2))
            if img.size[1] == 32 and img.size[0] == 32 or img.size[1] == 64 and img.size[0] == 64 or img.size[1] == 128 and img.size[0] == 128 or img.size[1] == 256 and img.size[0] == 256 or img.size[1] == 32 and img.size[0] == 64 or img.size[1] == 64 and img.size[0] == 32 or img.size[1] == 32 and img.size[0] == 128 or img.size[1] == 128 and img.size[0] == 32 or img.size[1] == 256 and img.size[0] == 32 or img.size[1] == 32 and img.size[0] == 256 or img.size[1] == 64 and img.size[0] == 128 or img.size[1] == 128 and img.size[0] == 64 or img.size[1] == 64 and img.size[0] == 256 or img.size[1] == 256 and img.size[0] == 64 or img.size[1] == 128 and img.size[0] == 256 or img.size[1] == 256 and img.size[0] == 128:
                textest2+=img.size[1]*img.size[0]*4+80+176
                if img.size[1] == 256 and img.size[0] == 256:
                    textest2+=16

        pad_lentex = f.tell() % 16
        if pad_lentex > 0:
            f.write(b"\0" * (16-pad_lentex))
            size2a_ = f.seek(size1a,1)
            f.seek(0)
            f.seek(144,1)
            for i, img in enumerate(bpy.data.images):
                f.write(pack("<I", size2a_+test2a))
                test2a+=img.size[1]*img.size[0]*4+80+176
            pad_len778 = f.tell() % 16
            if pad_len778 > 0:
                f.write(b"\0" * (16-pad_len778))

        for i, img in enumerate(bpy.data.images):
            if img.size[1] == 32 and img.size[0] == 32 or img.size[1] == 64 and img.size[0] == 64 or img.size[1] == 128 and img.size[0] == 128 or img.size[1] == 256 and img.size[0] == 256:
                pitch = (img.size[0]) * 4 // 4
                f.write(pack("<H", img.size[1]))
                f.write(pack("<H", 1))
                f.write(pack("<H", img.size[0]))
                f.write(pack("<H", 0))
                if pitch < 256:
                    f.write(pack("<I", pitch))
                else:
                    if img.size[1] == 256 and img.size[0] == 256:
                        f.write(pack("<I", pitch*4))
                    else:
                        f.write(pack("<I", 0))
                f.write(pack("B", 3))
                f.write(pack("B", 0))
                f.write(pack("B", 0))
                f.write(pack("B", 0x81))
                f.write(pack("<I", 20+96+img.size[1]*img.size[0]*4+80))
                f.write(pack("<I", img.size[1]*img.size[0]*4))
                if img.size[1] == 256 and img.size[0] == 256:
                    f.seek(-8,1)
                    f.write(pack("<I", 20+96+img.size[1]*img.size[0]*4+80+16))
                    f.write(pack("<I", img.size[1]*img.size[0]*4))
                f.write(pack("<I", 1))
                f.write(pack("<I", 1))
                f.write(pack("<I", 44))
                for i in range(44):
                    f.write(pack("B", 0))
                if img.size[1] == 256 and img.size[0] == 256:
                    f.seek(-44,1)
                    f.seek(-12,1)
                    f.write(pack("<I", 4))
                    f.write(pack("<I", 4))
                    f.write(pack("<I", 60))
                    for i in range(60):
                        f.write(pack("B", 0))
                f.write(pack("B", 5))
                f.write(pack("B", 1))
                if img.size[1] == 64 and img.size[0] == 64:
                    f.seek(-1,1)
                    f.write(pack("B", 4))
                elif img.size[1] == 128 and img.size[0] == 128:
                    f.seek(-1,1)
                    f.write(pack("B", 16))
                elif img.size[1] == 256 and img.size[0] == 256:
                    f.seek(-1,1)
                    f.write(pack("B", 64))
                f.write(pack("B", 0))
                f.write(pack("B", 96))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack("B", 5))
                f.write(pack("B", 1))
                if img.size[1] == 64 and img.size[0] == 64:
                    f.seek(-1,1)
                    f.write(pack("B", 4))
                elif img.size[1] == 128 and img.size[0] == 128:
                    f.seek(-1,1)
                    f.write(pack("B", 16))
                elif img.size[1] == 256 and img.size[0] == 256:
                    f.seek(-1,1)
                    f.write(pack("B", 64))
                f.write(pack("B", 0))
                f.write(pack("B", 80))
                f.write(pack("<I", 32771))
                f.write(pack(">I", 16))
                f.write(pack("<I", 14))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack("<I", 81))
                f.write(pack("<I", 0))
                f.write(pack("<I", img.size[1]))
                f.write(pack("<I", img.size[0]))
                f.write(pack("<I", 82))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack("<I", 0))
                f.write(pack("<I", 83))
                f.write(pack("<I", 0))
                f.write(pack("<H", int(0x80*2+img.size[1]*img.size[0]//512<<2//8//2<<7)))
                f.write(pack("<H", 0))
                f.write(pack("<H", 0))
                f.write(pack("<H", 2048))
                f.write(pack("<H", 0))
                f.write(pack("<H", 0))
                f.write(pack("<H", 0))
                f.write(pack("<H", 0))
                #int(0xC0*2+32*32//1024<<4//8//4<<7)
                idx1 = 0
                idx2 = 1
                idx3 = 2
                idx4 = 3
                for y in range(int(img.size[1])):
                    for x in range(int(img.size[0])):
                        f.write(pack("B", int(255*img.pixels[idx1])))
                        f.write(pack("B", int(255*img.pixels[idx2])))
                        f.write(pack("B", int(255*img.pixels[idx3])))
                        f.write(pack("B", int(127*img.pixels[idx4])))
                        idx1+=4
                        idx2+=4
                        idx3+=4
                        idx4+=4
                    
                for i in range(80):
                    f.write(pack("B", 0xCD))

        texmat1 = f.seek(texmatsize1,1)
        f.seek(0)
        f.seek(20,1)
        f.write(pack("<I", texmat1))
        texmats = f.seek(texmat1,0)
        for i, msh in enumerate(bpy.data.meshes):
            f.write(pack("<I", size1+texmats+test2))
            test2+=464

        pad_len = f.tell() % 16
        if pad_len > 0:
            f.write(b"\0" * (16-pad_len))
            size2 = f.seek(size1,1)
        """for i, msh in enumerate(bpy.data.meshes):
            f.write(pack("<I", size2+test3))
            test3+=464
                
            pad_len77 = f.tell() % 16
            if pad_len77 > 0:
                f.write(b"\0" * (16-pad_len77))"""

        matID=1
        texid=0
        for i, mat in enumerate(bpy.data.meshes):
            for i in range(364):
                f.write(pack("B", 0))
            f.write(pack("<f", 0.418045550584793))
            f.write(pack("<I", 19))
            for i in range(12):
                f.write(pack("B", 0))
            f.write(pack("<f", 0.5))
            f.write(pack("<f", 0.5))
            f.write(pack("<f", 0.5))
            for i in range(20):
                f.write(pack("B", 0))
            f.write(pack("<f", 0.991739988327026))
            f.write(pack("<I", texid))
            f.write(pack("<I", matID))
            f.write(pack("B", 0xA6))
            f.write(pack("B", 255))
            f.write(pack("B", 0))
            f.write(pack("B", 0))

            f.write(pack("<I", 0))
            f.write(pack("<I", 0))
            f.write(pack("<I", 0))
            f.write(pack("<I", 0))
            f.write(pack("<I", 0))
            f.write(pack("<I", 0))
            f.write(pack("B", 0))
            f.write(pack("B", 0))
            f.write(pack("B", 0))
            f.write(pack("B", 0xFF))
            f.write(pack("B", 0))
            f.write(pack("B", 0))
            f.write(pack("B", 0))
            f.write(pack("B", 0))

            texid+=1

            matID+=1
            
        namedt = f.seek(FileSize7,1)

        for pbone in ob.pose.bones:
            f.write(bytes(pbone.name, "utf-8"))
            f.write(pack("B", 0))

            pad_len2 = f.tell() % 64
            if pad_len2 > 0:
                f.write(b"\0" * (64-pad_len2))

        if len(pbone.name) >= 64:
            raise Exception("must be length 64 name bones")

        f.write(bytes("defaultLayer\x00\x00\x00\x00", "utf-8"))

        rotm1 = f.seek(FileSize3,1)
        characternamelength = 0
        for pbone in ob.pose.bones:
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<I", 144+FileSize7+464*len(bpy.data.meshes)+characternamelength+16))
            f.write(pack("b", ob.data.bones.find(pbone.parent.name) if pbone.parent is not None else -1))
            f.write(pack("<I", 1))
            for i in range(11):
                f.write(pack("B", 0))
            characternamelength+=16
        sclm1 = f.seek(FileSize4,1)

        for pbone in ob.pose.bones:
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 1))

        posm1 = f.seek(FileSize5,1)

        for pbone in ob.pose.bones:
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 0))
            f.write(pack("<f", 1))
            f.write(pack("<f", 0))
            f.write(pack("<f", -pbone.head[0]))
            f.write(pack("<f", -pbone.head[2]))
            f.write(pack("<f", -pbone.head[1]))
            f.write(pack("<f", 1))

        msh1s = f.seek(FileSize6,1)

        msh2s = f.seek(FileSize8,1)

        f.write(pack("<I", FileSize23))
        f.write(pack("<I", 0))
        f.write(pack("<I", FileSize24))
        f.write(pack("<I", FileSize25))
        f.write(pack("<I", 0))
        dsize1 = f.seek(FileSize23,1)
        f.seek(-20,1)
        f.write(pack("<I", dsize1))
        f.seek(16,1)
        f.write(bytes("defaultLayer\x00\x00\x00\x00", "utf-8"))

        dsize2 = f.seek(FileSize24,1)
        dsize2a = f.seek(FileSize25,1)
        f.seek(-36,1)
        f.seek(8,1)
        f.write(pack("<I", dsize2+16))
        f.write(pack("<I", dsize2a))
        f.seek(20,1)
        f.write(pack("<I", size1+144+16+test2))
        test2+=464

        pad_len = f.tell() % 16
        if pad_len > 0:
            f.write(b"\0" * (16-pad_len))
            size2 = f.seek(size1,1)
            f.seek(0)
            f.seek(144,1)
            for i, msh in enumerate(bpy.data.meshes):
                f.write(pack("<I", size2+test3))
                test3+=464
                
            pad_len77 = f.tell() % 16
            if pad_len77 > 0:
                f.write(b"\0" * (16-pad_len77))

        matID=0
        f.seek(0)
        f.seek(44,1)
        f.write(pack("<I", msh1s))
        
        f.seek(0)
        f.seek(76,1)
        f.write(pack("<I", msh2s))
        
        
        
        
        f.seek(0)
        f.seek(36,1)
        f.write(pack("<I", posm1))
            
        f.seek(0)
        f.seek(32,1)
        f.write(pack("<I", sclm1))
        f.seek(0)
        f.seek(28,1)
        f.write(pack("<I", rotm1))
        f.seek(0)
        f.seek(48,1)
        f.write(pack("<I", namedt))

        f.seek(0)
        size2 = f.seek(FileSize,2)
        f.seek(0)
        f.write(pack("<I", size2))
        f.seek(0)

    
