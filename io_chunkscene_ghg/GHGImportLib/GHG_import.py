from struct import unpack, pack, error
import os
import math
import bpy
import mathutils
import struct
from io import BytesIO as bio
try:
    from PIL import Image
    blender_image = True
except:
    ModuleNotFoundError: blender_image = False

def read_ghg_rgba(f, offset, width, height, name):
    f.seek(offset)

    data = f.read(width*height*4)
    
    

    if len(data) != width * height * 4:
        raise ValueError("not enough rgba textures")

    pil = Image.frombytes(
        "RGBA",
        (width, height),
        data
    )

    pil = pil.transpose(Image.Transpose.FLIP_TOP_BOTTOM)


    rgba = [
        c / (127 if i == 3 else 255) 
        for pixel in pil.getdata()
        for i, c in enumerate(pixel)
        
    ]

    image = bpy.data.images.new(
        name=name,
        width=width,
        height=height,
        alpha=True
    )

    image.pixels.foreach_set(rgba)
    image.update()
    
    f.seek(80,1)

    return image

def read_ghg_black(f, offset, width, height, name):
    f.seek(offset)

    data = f.read(width*height*4)
    
    

    if len(data) != width * height * 4:
        raise ValueError("not enough rgba textures")

    pil = Image.frombytes(
        "RGBA",
        (width, height),
        data
    )

    pil = pil.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    
    pixels=[]
    for r, g,b,a in pil.getdata():
        pixels.extend((0,0,0,1))

    image = bpy.data.images.new(
        name=name,
        width=width,
        height=height,
        alpha=True
    )

    image.pixels.foreach_set(pixels)
    image.update()
    
    f.seek(80,1)

    return image

def truncate_cstr(s: bytes) -> bytes:
    index = s.find(0)
    if index == -1: return s
    return s[:index]
def fetch_cstr(f: 'filelike') -> bytearray:
    build = bytearray()
    while 1:
        strbyte = f.read(1)
        if strbyte == b'\0' or not strbyte: break
        build += strbyte
    return build

def GHG_mesh(f, filepath):

    faceABC = -3
    faceBAC = -2
    faceCAB = -1

    a=0
    b=0
    c=0

    abc=0

    materialindicesIDX=[]

    meshdata={}

    idx_0x03010001=0

    matrixPose=[]

    materialcolors={}

    bonepallette =[]

    skin_portions={}
    vertex_offset=0

    portion_weights = []

    boneindices3=[]

    vertex_bone_indices = []

    boneindices=[]

    materials=[]

    mat_face=[]

    ma_id=-1

    

    ghg_idx_1=0

    blends=[]

    pos_x=0
    pos_y=0
    pos_z=0

    obj_names=[]

    mesh_idx=0

    positions_=[]

    brightnessMaterials=[]

    PoseBoneMatrix=[]

    ObjectBoneMatrix=[]

    skininfos={}

    matsizelists=[]
    imgsizelists=[]
    weightvertex3a=[]
    weights3a=[]
    vnz_z=[]
    blocks=[]

    vtx_id=[]

    weight_list = []
    
    vertexX1=[]
    vertexY1=[]
    vertexZ1=[]

    ghgIDX=0
    origGHGIDX=0

    uvs=[]
    vcols=[]

    weights1=[]
    weights2=[]
    weights3=[]
    weights4=[]

    Chunks_=[]

    diffusesR=[]
    diffusesG=[]
    diffusesB=[]
    diffusesA=[]

    vertices4=[]

    fa1_ba=-4
    fb1_ba=-3
    fc1_ba=-2

    fa1_b=-4
    fb1_b=-3
    fc1_b=-2
    fd1_b=-1

    fa1_a=-3
    fb1_a=-2
    fc1_a=-1

    skininfo=[]

    idx1a=0

    baseFace=[]

    faceA=-4
    faceB=-2
    faceC=-1

    bone_parentlist=[]
    

    vertices=[]
    faces=[]
    uvs1=[]

    vertices_0x03010001=[]
    faces_0x03010001=[]

    fa=-1
    fb=0
    fc=1

    fa_0x03010001=-1
    fb_0x03010001=0
    fc_0x03010001=1

    vertices3a=[]
    faces3a=[]
    uvs3a=[]

    vertices3ba=[]
    faces3ba=[]
    uvs3ba=[]

    
    vertices3=[]
    faces3=[]
    uvs3=[]

    faces3a=[]

    faa=-1
    fba=0
    fca=1

    faa1=-3
    fba1=-2
    fca1=-1

    faa1a=-1
    fba1a=0
    fca1a=1

    index4th=0

    idx_ = 0

    vverts=[]
    ffaces=[]

    coll = bpy.context.collection
    skel = bpy.data.armatures.new('GHG Skeleton')
    arma = bpy.data.objects.new('GHG Armature', skel)
    coll.objects.link(arma)
    bpy.context.view_layer.objects.active = arma
    bpy.ops.object.mode_set(mode = 'EDIT')
    bone_names=[]
    bone_indices = {}

    f.seek(0)
    FileSize_ = unpack("<I", f.read(4))[0]
    reserved = unpack("<I", f.read(4))[0]
    TextureCount = unpack("<I", f.read(4))[0]
    TextureEntrySize1 = unpack("<I", f.read(4))[0]
    MaterialCount = unpack("<I", f.read(4))[0]
    MaterialEntrySize1 = unpack("<I", f.read(4))[0]
    BoneCount = unpack("<I", f.read(4))[0]
    RotSclBoneEntrySize1 = unpack("<I", f.read(4))[0]
    SclBoneEntrySize1 = unpack("<I", f.read(4))[0]
    PosBoneEntrySize1 = unpack("<I", f.read(4))[0]
    ObjectCount = unpack("<I", f.read(4))[0]
    ObjectCountEntrySize1 = unpack("<I", f.read(4))[0]
    NamedtableEntrySize1 = unpack("<I", f.read(4))[0]
    NamedtableLength1,=unpack("<I", f.read(4))
    UnkCount1 = unpack("<I", f.read(4))[0]
    UnkCountEntrySize1 = unpack("<I", f.read(4))[0]
    UnkCount2 = unpack("<I", f.read(4))[0]
    UnkCountEntrySize2 = unpack("<I", f.read(4))[0]
    defaultlayercount = unpack("<I", f.read(4))[0]
    defaultlayerEntrySize1 = unpack("<I", f.read(4))[0]
    bsaEntrySize1 = unpack("<I", f.read(4))[0]
    for i in range(11):
        float01 = unpack("<f", f.read(4))[0]
        float01-=float01
    size01 = unpack("<I", f.read(4))[0]
    float02 = unpack("<f", f.read(4))[0]
    uvanimcount = unpack("<I", f.read(4))[0]
    uvanimSize1 = unpack("<I", f.read(4))[0]
    if TextureCount == 0:
        if MaterialEntrySize1 == 144 or MaterialEntrySize1 == 148 or MaterialEntrySize1 == 152:
            if MaterialCount == 0:
                pass
            elif MaterialCount == 1:
                f.seek(0)
                f.seek(MaterialEntrySize1,0)
                matentrysize1 = unpack("<I", f.read(4))[0]
                f.seek(matentrysize1,0)
                for i in range(MaterialCount):
                    f.seek(288,1)
                    matFlg = unpack("<I", f.read(4))[0]
                    RNDRSTREAMrs = unpack("<I", f.read(4))[0]
                    f.seek(28,1)
                    AnimatedRed = unpack("<I", f.read(4))[0]
                    AnimatedGreen = unpack("<I", f.read(4))[0]
                    AnimatedBlue = unpack("<I", f.read(4))[0]
                    f.seek(4,1)
                    matFlg2 = unpack("<I", f.read(4))[0]
                    f.seek(4,1)
                    VARIPTR = unpack("<I", f.read(4))[0]
                    snext = unpack("<I", f.read(4))[0]
                    slast = unpack("<I", f.read(4))[0]
                    next1 = unpack("<I", f.read(4))[0]
                    attrib = unpack("<f", f.read(4))[0]
                    matFlg3 = unpack("<I", f.read(4))[0]
                    ambientR = unpack("<f", f.read(4))[0]
                    ambientG = unpack("<f", f.read(4))[0]
                    ambientB = unpack("<f", f.read(4))[0]
                    diffuseR = unpack("<f", f.read(4))[0]
                    diffuseG = unpack("<f", f.read(4))[0]
                    diffuseB = unpack("<f", f.read(4))[0]
                    fx1 = unpack("<f", f.read(4))[0]
                    fx2 = unpack("<f", f.read(4))[0]
                    fx3 = unpack("<f", f.read(4))[0]
                    fx4 = unpack("<f", f.read(4))[0]
                    power = unpack("<f", f.read(4))[0]
                    allpha = unpack("<f", f.read(4))[0]
                    tid = unpack("<I", f.read(4))[0]
                    mid = unpack("<I", f.read(4))[0]
                    k = unpack("<H", f.read(2))[0]
                    L = unpack("B", f.read(1))[0]
                    uvanmmode = unpack("B", f.read(1))[0]
                    du = unpack("<f", f.read(4))[0]
                    dv = unpack("<f", f.read(4))[0]
                    su = unpack("<f", f.read(4))[0]
                    sv = unpack("<f", f.read(4))[0]
                    multi_next = unpack("<I", f.read(4))[0]
                    contt = unpack("B", f.read(1))[0]
                    fxid = unpack("B", f.read(1))[0]
                    specialid = unpack("B", f.read(1))[0]
                    pad01 = unpack("B", f.read(1))[0]
                    pad02 = unpack("B", f.read(1))[0]
                    pad03 = unpack("B", f.read(1))[0]
                    pad04 = unpack("B", f.read(1))[0]
                    pad05 = unpack("B", f.read(1))[0]
                    pad06 = unpack("B", f.read(1))[0]
                    pad07 = unpack("B", f.read(1))[0]
                    pad08 = unpack("B", f.read(1))[0]
                    pad09 = unpack("B", f.read(1))[0]
                    diffusesR.append(min(diffuseR,1))
                    diffusesG.append(min(diffuseG,1))
                    diffusesB.append(min(diffuseB,1))
                    diffusesA.append(min(allpha,1))
                
                f.seek(0)
                f.seek(NamedtableEntrySize1,0)
                ntbl_buffer = bio(f.read(NamedtableLength1))
                name_i = 0
                while 1:
                    name = fetch_cstr(ntbl_buffer).decode('ascii')
                    if not name: break
                    name_i+=1
                f.seek(0)
                f.seek(RotSclBoneEntrySize1,0)
                for i in range(BoneCount):
                    mrscl1 = unpack("<f", f.read(4))[0]
                    mrscl2 = unpack("<f", f.read(4))[0]
                    mrscl3 = unpack("<f", f.read(4))[0]
                    mrscl4 = unpack("<f", f.read(4))[0]
                    mrscl5 = unpack("<f", f.read(4))[0]
                    mrscl6 = unpack("<f", f.read(4))[0]
                    mrscl7 = unpack("<f", f.read(4))[0]
                    mrscl8 = unpack("<f", f.read(4))[0]
                    mrscl9 = unpack("<f", f.read(4))[0]
                    mrsc20 = unpack("<f", f.read(4))[0]
                    mrsc21 = unpack("<f", f.read(4))[0]
                    mrsc22 = unpack("<f", f.read(4))[0]
                    f.seek(16,1)
                    bdiv4_v00 = unpack("<f", f.read(4))[0]
                    bdiv4_v04 = unpack("<f", f.read(4))[0]
                    bdiv4_v08 = unpack("<f", f.read(4))[0]
                    f.seek(4,1)
                    bone_parent,=unpack("b", f.read(1))
                    bone_parentlist.append(bone_parent)

                    name_offset,=unpack("<L", f.read(4)) # WHAT doesnt work
                    f.seek(11,1)
                    try:
                        ntbl_buffer.seek(name_offset-1)
                    except:
                        ValueError
                f.seek(0)
                f.seek(PosBoneEntrySize1,0)
                for i in range(BoneCount):
                    ScaleX = unpack("<f", f.read(4))[0]
                    rotationz = unpack("<f", f.read(4))[0]
                    rotationy = unpack("<f", f.read(4))[0]
                    null1 = unpack("<f", f.read(4))[0]
                    nrotationz = unpack("<f", f.read(4))[0]
                    ScaleY = unpack("<f", f.read(4))[0]
                    rotationx = unpack("<f", f.read(4))[0]
                    nrotationy = unpack("<f", f.read(4))[0]
                    null2 = unpack("<f", f.read(4))[0]
                    nrotationx = unpack("<f", f.read(4))[0]
                    ScaleZ = unpack("<f", f.read(4))[0]
                    null3 = unpack("<f", f.read(4))[0]
                    posx = -unpack("<f", f.read(4))[0]
                    posy = -unpack("<f", f.read(4))[0]
                    posz = -unpack("<f", f.read(4))[0]
                    ScaleW = unpack("<f", f.read(4))[0]
                    m1 = ([ScaleX,rotationz,rotationy,null1])
                    m2 = ([nrotationz,ScaleY,rotationx,nrotationy])
                    m3 = ([null2,nrotationx,ScaleZ,null3])
                    m4 = ([posx,posy,posz,ScaleW])

                    matrix = mathutils.Matrix([m1,m3,m2,m4]).inverted().to_3x3().transposed()
                    bone_name = fetch_cstr(ntbl_buffer).decode('ascii')
                    
                    bone_names.append(i)
                    

                    bone = skel.edit_bones.new(bone_name)
                    
                    bone.tail = mathutils.Vector([0,0,0.03])
                    
                    bone.head = ([
                        posx,
                        posy,
                        posz,
                    ])
                    
                    bone.length = -0.03
                    
                    bone.transform(matrix)
                for bone_id, bone_parent in enumerate(bone_parentlist):
                    if bone_parent < 0: continue # root bone is set to -1
                    skel.edit_bones[bone_id].parent = skel.edit_bones[bone_parent]
                bpy.ops.object.mode_set(mode = 'OBJECT')
                f.seek(0)
                Chunks = f.read()
                f.seek(0)

                while f.tell() < len(Chunks):
                    Chunk = f.read(4)
                    if Chunk == b"\x03\x01\x00\x01":
                        f.seek(2,1)
                        vertexCount2 = unpack("B", f.read(1))[0]
                        flag_2 = unpack("B", f.read(1))[0]
                        if flag_2 == 0x6C:
                            if vertexCount2 == 0:
                                pass
                            elif vertexCount2 == 1:
                                pass
                            elif vertexCount2 == 2:
                                pass
                            elif vertexCount2:
                                for j in range(vertexCount2):
                                    vx = unpack("<f", f.read(4))[0]
                                    vy = unpack("<f", f.read(4))[0]
                                    vz = unpack("<f", f.read(4))[0]
                                    type4 = unpack("B", f.read(1))[0]==False
                                    value1a = unpack("B", f.read(1))[0]
                                    normalZ_ = unpack("<h", f.read(2))[0]
                                    static_vx = round(vx,3)
                                    static_vy = round(vy,3)
                                    static_vz = round(vz,3)
                                    
                                    vertices.append([static_vx,static_vz,static_vy])
                                    weights1,=[j]
                                    fa+=1
                                    fb+=1
                                    fc+=1
                                    if type4 > 0:
                                        faces.append([abs(j+j+type4-type4-1+fa-j-j-1+j%2),abs(j-j+type4-type4+1+fb-2-1+j-j-j%2),abs(j+type4-type4+fc-j+2-4)])
                                        
                                        

                    elif Chunk == b"\x04\x02\x00\x01":
                        f.seek(2,1)
                        vertexCount2a = unpack("B", f.read(1))[0]//2
                        flag_2a = unpack("B", f.read(1))[0]
                        if flag_2a == 0x6C:
                            pointer3 = f.tell()
                            if vertexCount2a == 0:
                                pass
                            elif vertexCount2a == 1:
                                pass
                            elif vertexCount2a == 2:
                                pass
                            elif vertexCount2a:
                                for j in range(vertexCount2a):
                                    vxa = unpack("<f", f.read(4))[0]
                                    vya = unpack("<f", f.read(4))[0]
                                    vza = unpack("<f", f.read(4))[0]
                                    brightness = unpack("<f", f.read(4))[0]
                                    uvx3a = unpack("<f", f.read(4))[0]
                                    uvy3a = unpack("<f", f.read(4))[0]
                                    unk3a = unpack("<f", f.read(4))[0]
                                    type4a = unpack("B", f.read(1))[0]==False
                                    value1aa = unpack("B", f.read(1))[0]
                                    normalZa_ = unpack("<h", f.read(2))[0]
                                    static_vxa = round(vxa,3)
                                    static_vya = round(vya,3)
                                    static_vza = round(vza,3)
                                    
                                    
                                    vertices3.append([static_vxa,static_vza,static_vya])
                                    uvs3.append([uvx3a,-uvy3a])
                                    faa+=1
                                    fba+=1
                                    fca+=1
                                    if type4a > 0:
                                        faces3.append([abs(j+j+type4a-type4a-1+faa-j-j-1+j%2),abs(j-j+type4a-type4a+1+fba-2-1+j-j-j%2),abs(j+type4a-type4a+fca-j+2-4)])
                                        
                f.seek(0)
                data = f.read()

                # Find 0x03020001 vertex blocks
                signature = b"\x03\x02\x00\x01\x03\x80"

                found = 0
                count = 0

                while True:

                    offset = data.find(signature, found)

                    if offset == -1:
                        break

                    f.seek(offset + 6)

                    onetest = f.read(1)[0]
                    twotest = f.read(1)[0]

                    found = f.tell()

                    # Original QuickBMS conditions
                    if twotest == 109 and found % 4 == 0:

                        nuv = onetest // 2

                        minimum = count
                        count += nuv
                        maximum = count

                        blocks.append(
                            (minimum, maximum, nuv, found)
                        )

                # Read vertices and faces
                for minimum, maximum, nuv, loc in blocks:

                    f.seek(loc)

                    # 0x03020001 vertices
                    for i in range(nuv):

                        x, y, z = struct.unpack(
                            "<3h", f.read(6)
                        )
                        
                        fnz = struct.unpack(
                            "<h", f.read(2)
                        )[0] / 4096.0
                        
                        
                        uvx, uvy = struct.unpack("<2h", f.read(4))

                        x1=x
                        y1=y
                        z1=z

                        x1/=4096
                        y1/=4096
                        z1/=4096

                        ux1=uvx
                        uy1=uvy


                        ux1/=4096
                        uy1/=4096
                        
                        

                        # Remaining vertex data
                        f.seek(4, 1)

                        vertices3a.append((round(float(x1),4), round(float(z1),4), round(float(y1),4)))
                        
                        uvs3a.append((round(float(ux1),4), round(float(-uy1),4)))
                        
                        vnz_z.append(round(fnz,4))
                    offset1aaa = f.read(4)
                    if offset1aaa == b"\x03\x01\x00\x01":
                        offset2aaa = f.read(4)
                        if offset2aaa == b"\x01\x00\x00\x05":
                            f.seek(4,1)
                            triangleXScale = unpack("<f", f.read(4))[0]
                            triangleYScale = unpack("<f", f.read(4))[0]
                            triangleZScale = unpack("<f", f.read(4))[0]
                            triangleWScale = unpack("<f", f.read(4))[0]
                            sx = 65536/ triangleXScale if triangleXScale else 1
                            sy = 65536/ triangleYScale if triangleYScale else 1
                            sz = 65536/ triangleZScale if triangleZScale else 1
                            for i in range(minimum, maximum):
                                x, z, y = vertices3a[i]
                                
                                vertices3a[i] = (
                                    x * sx,
                                    z * sz,
                                    y * sy
                                    
                                )
                                        
                    weightoffset = data.find(b"\x05\xC0",f.tell())
                    
                    if weightoffset != -1:
                        f.seek(weightoffset+2)
                        
                        weightcount = unpack("B", f.read(1))[0]
                        weightflag = unpack("B", f.read(1))[0]
                        if weightflag == 0x6E:
                            for i in range(weightcount):
                                w1 = unpack("B", f.read(1))[0]
                                w2 = unpack("B", f.read(1))[0]
                                w3 = unpack("B", f.read(1))[0]
                                null = unpack("B", f.read(1))[0]*0

                                w1/=255
                                w2/=255
                                w3/=255
                                    
                                    
                                    
                                
                                    
                                weights3a.append([w1,w2,w3])

                                
                                     
                                
                    # 0x803F83C0 faces
                    offsetset = data.find(
                        b"\x80\x3F\x83\xC0",
                        f.tell()
                    )

                    if offsetset == -1:
                        continue

                    f.seek(offsetset + 4)

                    uu = f.read(1)[0]
                    un = f.read(1)[0]

                    indices = []
                    flags = []

                    for i in range(uu * 4):

                        value = f.read(1)[0]

                        if value > 127:
                            index = (value - 128) // 3
                            flag = 128
                        else:
                            index = value // 3
                            flag = 0

                        indices.append(index)
                        flags.append(flag)

                    # Original face combinations
                    hhhggg = maximum - 1

                    for i in range(len(indices) - 2):

                        a = indices[i] + minimum
                        b = indices[i + 1] + minimum
                        c = indices[i + 2] + minimum

                        if max(a, b, c) > hhhggg:
                            continue

                        if flags[i + 2] != 128:

                            faces3a.append((a, b, c))

                                    
                                
                                
    elif TextureCount != 0:
        if TextureEntrySize1 == 144 or TextureEntrySize1 == 148 or TextureEntrySize1 == 152:
            f.seek(TextureEntrySize1,0)
            for i in range(TextureCount):
                TextureEntrySizeList1 = unpack("<I", f.read(4))[0]
                imgsizelists.append([TextureEntrySizeList1])
            for i, imga in enumerate(imgsizelists):
                f.seek(imga[0],0)
                width = unpack("<H", f.read(2))[0]
                type1 = unpack("<H", f.read(2))[0]
                height = unpack("<H", f.read(2))[0]
                type2 = unpack("<H", f.read(2))[0]
                pitch = unpack("<I", f.read(4))[0]
                flag1 = unpack("B", f.read(1))[0]
                flag2 = unpack("B", f.read(1))[0]
                flag3 = unpack("B", f.read(1))[0]
                flag4 = unpack("B", f.read(1))[0]&0x80
                imgSize1 = unpack("<I", f.read(4))[0]
                imgSize2 = unpack("<I", f.read(4))[0]
                type3 = unpack("<I", f.read(4))[0]
                type4 = unpack("<I", f.read(4))[0]
                if type4 == 0:
                    textureRumble1 = unpack("B", f.read(1))[0]
                    bitmaskFlag1 = unpack("B", f.read(1))[0]
                    zero1 = unpack("B", f.read(1))[0]
                    flags1a = unpack("B", f.read(1))[0]
                    zero2 = unpack("<I", f.read(4))[0]
                    zero3 = unpack("<I", f.read(4))[0]
                    textureRumble2 = unpack("B", f.read(1))[0]
                    bitmaskFlag2 = unpack("B", f.read(1))[0]
                    zero2 = unpack("B", f.read(1))[0]
                    flags2a = unpack("B", f.read(1))[0]
                    type5 = unpack("B", f.read(1))[0]
                    value1 = unpack("B", f.read(1))[0]
                    zero3 = unpack("<H", f.read(2))[0]
                    depth = unpack(">I", f.read(4))[0]
                    size_1aa = unpack("<I", f.read(4))[0]
                    zero4 = unpack("<I", f.read(4))[0]
                    zero5 = unpack("<I", f.read(4))[0]
                    zero6 = unpack("<I", f.read(4))[0]
                    flags1 = unpack("<I", f.read(4))[0]
                    zero7 = unpack("<I", f.read(4))[0]
                    comprWidth = unpack("<I", f.read(4))[0]
                    comprHeight = unpack("<I", f.read(4))[0]
                    flags2 = unpack("<I", f.read(4))[0]
                    zero8 = unpack("<I", f.read(4))[0]
                    zero9 = unpack("<I", f.read(4))[0]
                    zero10 = unpack("<I", f.read(4))[0]
                    flags3 = unpack("<I", f.read(4))[0]
                    zero11 = unpack("<I", f.read(4))[0]
                    palleteOffset = unpack("<H", f.read(2))[0]
                    f.seek(14,1)
                    if blender_image:
                        if type5 == 3:
                            if palleteOffset == 0x8008:
                                numColors = 16
                                pallete = []
                                for _ in range(numColors):
                                    r = unpack("B", f.read(1))[0]
                                    g = unpack("B", f.read(1))[0]
                                    b = unpack("B", f.read(1))[0]
                                    a = unpack("B", f.read(1))[0]

                                    pallete.append((
                                        r/255.0,
                                        g/255.0,
                                        b/255.0,
                                        a/127.0
                                    ))
                                f.seek(32,1)
                                size1abcA = unpack("<I", f.read(4))[0]
                                size2abcA = unpack("<I", f.read(4))[0]
                                type1abcA = unpack("<I", f.read(4))[0]
                                type2abcA = unpack("<I", f.read(4))[0]
                                if type2abcA != 0:
                                    padsize1A = unpack("<I", f.read(4))[0]
                                    f.seek(padsize1A,1)
                                    f.seek(96,1)
                                elif type2abcA == 0:
                                    f.seek(96,1)
                                indexed_data = f.read((width*height)//2)

                                pixels = []

                                for  pair in indexed_data:
                                    lo = pair & 0x0F
                                    hi = pair >> 4

                                    pixels.extend(pallete[lo])
                                    pixels.extend(pallete[hi])

                                
                                image = bpy.data.images.new(
                                    "GHG_0x8008",
                                    width=width,
                                    height=height,
                                    alpha=True
                                )

                                stride = width * 4
                                pixels = [
                                    c
                                    for y in reversed(range(height))
                                    for c in pixels[y*stride:(y+1)*stride]
                                ]

                                image.pixels.foreach_set(pixels)
                                image.update()
                                image.pack()
                            elif palleteOffset == 0x8080:
                                numColors = 256
                                centered=True
                                parts = numColors // 32
                                stripes = 2
                                colors = 8
                                blocks_ = 2

                                raw_pallete = [
                                    unpack("4B", f.read(4))
                                    for _ in range(numColors)
                                ]
                                pallete = []

                                for part in range(parts):
                                    for block in range(blocks_):
                                        for stripe in range(stripes):
                                            for color in range(colors):
                                                idx = (
                                                    part * colors * stripes * blocks_
                                                    + block * colors
                                                    + stripe * stripes * colors
                                                    + color
                                                )

                                                r,g,b,a = raw_pallete[idx]
                                                pallete.append((r,g,b,a))

                                f.seek(32,1)
                                size1abc = unpack("<I", f.read(4))[0]
                                size2abc = unpack("<I", f.read(4))[0]
                                type1abc = unpack("<I", f.read(4))[0]
                                type2abc = unpack("<I", f.read(4))[0]
                                if type2abc != 0:
                                    padsize1 = unpack("<I", f.read(4))[0]
                                    f.seek(padsize1,1)
                                    f.seek(96,1)
                                elif type2abc == 0:
                                    f.seek(96,1)
                                indexed_data = f.read(height*width)

                                pixels=[]
                                for idx in indexed_data:
                                    r,g,b,a = pallete[idx]
                                    pixels.extend((r,g,b,a))

                                        

                                
                                    
                                if len(pixels) == height*width*4:

                                    pil_image = Image.frombytes(
                                        "P",
                                        (width, height),
                                        indexed_data
                                    )

                                    rgba_pallete = bytes(
                                        c for rgba in pallete for c in rgba
                                        )
                                    pil_image.putpalette(
                                        rgba_pallete,
                                        rawmode="RGBA"
                                        )

                                    pil_image = pil_image.convert("RGBA")

                                    pil_image = pil_image.transpose(Image.Transpose.FLIP_TOP_BOTTOM)


                                    pixels = [
                                        c / (127 if i % 4 == 3 else 255)
                                        for i, c in enumerate(pil_image.tobytes())
                                    ]
                                    

                                    texture = bpy.data.images.new(name="GHG_0x8080",width=width,height=height,alpha=True)
                                    texture.pixels.foreach_set(pixels)
                                    texture.update()
                                    texture.pack()
                                else:
                                    print(len(pixels))
                        elif type5 == 2:
                            if palleteOffset == 0x8008:
                                numColors = 16
                                pallete = []
                                for _ in range(numColors):
                                    r = unpack("B", f.read(1))[0]
                                    g = unpack("B", f.read(1))[0]
                                    b = unpack("B", f.read(1))[0]
                                    a = unpack("B", f.read(1))[0]

                                    pallete.append((
                                        r/255.0*0,
                                        g/255.0*0,
                                        b/255.0*0,
                                        a/127.0*0+1
                                    ))
                                f.seek(32,1)
                                size1abc = unpack("<I", f.read(4))[0]
                                size2abc = unpack("<I", f.read(4))[0]
                                type1abc = unpack("<I", f.read(4))[0]
                                type2abc = unpack("<I", f.read(4))[0]
                                if type2abc != 0:
                                    padsize1 = unpack("<I", f.read(4))[0]
                                    f.seek(padsize1,1)
                                    f.seek(96,1)
                                elif type2abc == 0:
                                    f.seek(96,1)
                                indexed_data = f.read((width*height)//2)

                                pixels = []

                                for  pair in indexed_data:
                                    lo = pair & 0x0F
                                    hi = pair >> 4

                                    pixels.extend(pallete[lo])
                                    pixels.extend(pallete[hi])

                                
                                image = bpy.data.images.new(
                                    "GHG_0x8008_black",
                                    width=width,
                                    height=height,
                                    alpha=True
                                )

                                stride = width * 4
                                pixels = [
                                    c
                                    for y in reversed(range(height))
                                    for c in pixels[y*stride:(y+1)*stride]
                                ]

                                image.pixels.foreach_set(pixels)
                                image.update()
                                image.pack()
                            elif palleteOffset == 0x8080:
                                numColors = 256

                                parts = numColors // 32
                                stripes = 2
                                colors = 8
                                blocks_ = 2

                                raw_pallete = [
                                    unpack("4B", f.read(4))
                                    for _ in range(numColors)
                                ]
                                pallete = []

                                for part in range(parts):
                                    for block in range(blocks_):
                                        for stripe in range(stripes):
                                            for color in range(colors):
                                                idx = (
                                                    part * colors * stripes * blocks_
                                                    + block * colors
                                                    + stripe * stripes * colors
                                                    + color
                                                )

                                                r,g,b,a = raw_pallete[idx]
                                                pallete.append((r/255*0,g/255*0,b/255*0,1))

                                f.seek(32,1)
                                size1abc = unpack("<I", f.read(4))[0]
                                size2abc = unpack("<I", f.read(4))[0]
                                type1abc = unpack("<I", f.read(4))[0]
                                type2abc = unpack("<I", f.read(4))[0]
                                if type2abc != 0:
                                    padsize1 = unpack("<I", f.read(4))[0]
                                    f.seek(padsize1,1)
                                    f.seek(96,1)
                                elif type2abc == 0:
                                    f.seek(96,1)
                                indexed_data = f.read(height*width)

                                pixels=[]
                                for idx in indexed_data:
                                    r,g,b,a = pallete[idx]
                                    pixels.extend((r,g,b,a))
                                    
                                if len(pixels) == height*width*4:
                                    

                                    texture = bpy.data.images.new(name="GHG_0x8080_black",width=width,height=height,alpha=True)
                                    texture.pixels.foreach_set(pixels)
                                    texture.update()
                                    texture.pack()
                                else:
                                    print(len(pixels))
                    else:
                        if type5 == 3:
                            if palleteOffset == 0x8008:
                                numColors = 16
                                pallete = []
                                for _ in range(numColors):
                                    r = unpack("B", f.read(1))[0]
                                    g = unpack("B", f.read(1))[0]
                                    b = unpack("B", f.read(1))[0]
                                    a = unpack("B", f.read(1))[0]

                                    pallete.append((
                                        r/255.0,
                                        g/255.0,
                                        b/255.0,
                                        a/127.0
                                    ))
                                f.seek(32,1)
                                size1abc = unpack("<I", f.read(4))[0]
                                size2abc = unpack("<I", f.read(4))[0]
                                type1abc = unpack("<I", f.read(4))[0]
                                type2abc = unpack("<I", f.read(4))[0]
                                if type2abc != 0:
                                    padsize1 = unpack("<I", f.read(4))[0]
                                    f.seek(padsize1,1)
                                    f.seek(96,1)
                                elif type2abc == 0:
                                    f.seek(96,1)
                                indexed_data = f.read((width*height)//2)

                                pixels = []

                                for  pair in indexed_data:
                                    lo = pair & 0x0F
                                    hi = pair >> 4

                                    pixels.extend(pallete[lo])
                                    pixels.extend(pallete[hi])

                                
                                image = bpy.data.images.new(
                                    "GHG_0x8008",
                                    width=width,
                                    height=height,
                                    alpha=True
                                )

                                stride = width * 4
                                pixels = [
                                    c
                                    for y in reversed(range(height))
                                    for c in pixels[y*stride:(y+1)*stride]
                                ]

                                image.pixels.foreach_set(pixels)
                                image.update()
                                image.pack()
                            elif palleteOffset == 0x8080:
                                numColors = 256

                                parts = numColors // 32
                                stripes = 2
                                colors = 8
                                blocks_ = 2

                                raw_pallete = [
                                    unpack("4B", f.read(4))
                                    for _ in range(numColors)
                                ]
                                pallete = []

                                for part in range(parts):
                                    for block in range(blocks_):
                                        for stripe in range(stripes):
                                            for color in range(colors):
                                                idx = (
                                                    part * colors * stripes * blocks_
                                                    + block * colors
                                                    + stripe * stripes * colors
                                                    + color
                                                )

                                                r,g,b,a = raw_pallete[idx]
                                                pallete.append((r/255,g/255,b/255,a/127))

                                f.seek(32,1)
                                size1abc = unpack("<I", f.read(4))[0]
                                size2abc = unpack("<I", f.read(4))[0]
                                type1abc = unpack("<I", f.read(4))[0]
                                type2abc = unpack("<I", f.read(4))[0]
                                if type2abc != 0:
                                    padsize1 = unpack("<I", f.read(4))[0]
                                    f.seek(padsize1,1)
                                    f.seek(96,1)
                                elif type2abc == 0:
                                    f.seek(96,1)
                                indexed_data = f.read(height*width)

                                pixels=[]
                                for idx in indexed_data:
                                    r,g,b,a = pallete[idx]
                                    pixels.extend((r,g,b,a))
                                    
                                if len(pixels) == height*width*4:
                                    

                                    texture = bpy.data.images.new(name="GHG_0x8080",width=width,height=height,alpha=True)
                                    texture.pixels.foreach_set(pixels)
                                    texture.flip(use_flip_y=True)
                                    texture.update()
                                    texture.pack()
                                else:
                                    print(len(pixels))
                        elif type5 == 2:
                            if palleteOffset == 0x8008:
                                numColors = 16
                                pallete = []
                                for _ in range(numColors):
                                    r = unpack("B", f.read(1))[0]
                                    g = unpack("B", f.read(1))[0]
                                    b = unpack("B", f.read(1))[0]
                                    a = unpack("B", f.read(1))[0]

                                    pallete.append((
                                        r/255.0*0,
                                        g/255.0*0,
                                        b/255.0*0,
                                        a/127.0*0+1
                                    ))
                                f.seek(32,1)
                                size1abc = unpack("<I", f.read(4))[0]
                                size2abc = unpack("<I", f.read(4))[0]
                                type1abc = unpack("<I", f.read(4))[0]
                                type2abc = unpack("<I", f.read(4))[0]
                                if type2abc != 0:
                                    padsize1 = unpack("<I", f.read(4))[0]
                                    f.seek(padsize1,1)
                                    f.seek(96,1)
                                elif type2abc == 0:
                                    f.seek(96,1)
                                indexed_data = f.read((width*height)//2)

                                pixels = []

                                for  pair in indexed_data:
                                    lo = pair & 0x0F
                                    hi = pair >> 4

                                    pixels.extend(pallete[lo])
                                    pixels.extend(pallete[hi])

                                
                                image = bpy.data.images.new(
                                    "GHG_0x8008_black",
                                    width=width,
                                    height=height,
                                    alpha=True
                                )

                                stride = width * 4
                                pixels = [
                                    c
                                    for y in reversed(range(height))
                                    for c in pixels[y*stride:(y+1)*stride]
                                ]

                                image.pixels.foreach_set(pixels)
                                image.update()
                                image.pack()
                            elif palleteOffset == 0x8080:
                                numColors = 256

                                parts = numColors // 32
                                stripes = 2
                                colors = 8
                                blocks_ = 2

                                raw_pallete = [
                                    unpack("4B", f.read(4))
                                    for _ in range(numColors)
                                ]
                                pallete = []

                                for part in range(parts):
                                    for block in range(blocks_):
                                        for stripe in range(stripes):
                                            for color in range(colors):
                                                idx = (
                                                    part * colors * stripes * blocks_
                                                    + block * colors
                                                    + stripe * stripes * colors
                                                    + color
                                                )

                                                r,g,b,a = raw_pallete[idx]
                                                pallete.append((r/255*0,g/255*0,b/255*0,1))

                                f.seek(32,1)
                                size1abc = unpack("<I", f.read(4))[0]
                                size2abc = unpack("<I", f.read(4))[0]
                                type1abc = unpack("<I", f.read(4))[0]
                                type2abc = unpack("<I", f.read(4))[0]
                                if type2abc != 0:
                                    padsize1 = unpack("<I", f.read(4))[0]
                                    f.seek(padsize1,1)
                                    f.seek(96,1)
                                elif type2abc == 0:
                                    f.seek(96,1)
                                indexed_data = f.read(height*width)

                                pixels=[]
                                for idx in indexed_data:
                                    r,g,b,a = pallete[idx]
                                    pixels.extend((r,g,b,a))
                                    
                                if len(pixels) == height*width*4:
                                    

                                    texture = bpy.data.images.new(name="GHG_0x8080_black",width=width,height=height,alpha=True)
                                    texture.pixels.foreach_set(pixels)
                                    texture.update()
                                    texture.pack()
                                else:
                                    print(len(pixels))
                elif type4 != 0:
                    padsize1 = unpack("<I", f.read(4))[0]
                    f.seek(padsize1,1)
                    textureRumble1 = unpack("B", f.read(1))[0]
                    bitmaskFlag1 = unpack("B", f.read(1))[0]
                    zero1 = unpack("B", f.read(1))[0]
                    flags1a = unpack("B", f.read(1))[0]
                    zero2 = unpack("<I", f.read(4))[0]
                    zero3 = unpack("<I", f.read(4))[0]
                    textureRumble2 = unpack("B", f.read(1))[0]
                    bitmaskFlag2 = unpack("B", f.read(1))[0]
                    zero2 = unpack("B", f.read(1))[0]
                    flags2a = unpack("B", f.read(1))[0]
                    type5 = unpack("B", f.read(1))[0]
                    value1 = unpack("B", f.read(1))[0]
                    zero3 = unpack("<H", f.read(2))[0]
                    depth = unpack(">I", f.read(4))[0]
                    size_1aa = unpack("<I", f.read(4))[0]
                    zero4 = unpack("<I", f.read(4))[0]
                    zero5 = unpack("<I", f.read(4))[0]
                    zero6 = unpack("<I", f.read(4))[0]
                    flags1 = unpack("<I", f.read(4))[0]
                    zero7 = unpack("<I", f.read(4))[0]
                    comprWidth = unpack("<I", f.read(4))[0]
                    comprHeight = unpack("<I", f.read(4))[0]
                    flags2 = unpack("<I", f.read(4))[0]
                    zero8 = unpack("<I", f.read(4))[0]
                    zero9 = unpack("<I", f.read(4))[0]
                    zero10 = unpack("<I", f.read(4))[0]
                    flags3 = unpack("<I", f.read(4))[0]
                    zero11 = unpack("<I", f.read(4))[0]
                    palleteOffset = unpack("<H", f.read(2))[0]
                    f.seek(14,1)
                    if blender_image:
                        if type5 == 2:
                            if palleteOffset == 0x8100:
                                texture = read_ghg_black(
                                    f,
                                    offset=f.tell(),
                                    width=32,
                                    height=32,
                                    name="GHG 0x8100 RGBA"
                                )
                            elif palleteOffset == 0x8400:
                                texture = read_ghg_black(
                                    f,
                                    offset=f.tell(),
                                    width=64,
                                    height=64,
                                    name="GHG 0x8400 RGBA"
                                )
                            elif palleteOffset == 0x8600:
                                if comprWidth == 64 and comprHeight == 128:
                                    width=64
                                    height=128
                                    data = f.read(width*height*3)
                                    
                                    pil = Image.frombytes(
                                        "RGB",
                                        (width,height),
                                        data
                                    )
                                    
                                    pil = pil.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
                                    
                                    pil = pil.convert("RGBA")
                                    
                                    rgba = [
                                        c / 255
                                        for pixel in pil.getdata()
                                        for c in pixel
                                    ]
                                    
                                    image = bpy.data.images.new(
                                        name="GHG 0x8600 RGBA",
                                        width=64,
                                        height=128,
                                    )
                                    
                                    image.pixels.foreach_set(rgba)
                                    image.update()
                                    f.seek(80,1)
                                elif comprWidth == 128 and comprHeight == 64:
                                    width=128
                                    height=64
                                    data = f.read(width*height*3)
                                    
                                    pil = Image.frombytes(
                                        "RGB",
                                        (width,height),
                                        data
                                    )
                                    
                                    pil = pil.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
                                    
                                    pil = pil.convert("RGBA")
                                    
                                    rgba = [
                                        c / 255
                                        for pixel in pil.getdata()
                                        for c in pixel
                                    ]
                                    
                                    image = bpy.data.images.new(
                                        name="GHG 0x8600 RGBA",
                                        width=128,
                                        height=64,
                                    )
                                    
                                    image.pixels.foreach_set(rgba)
                                    image.update()
                                    f.seek(80,1)
                            elif palleteOffset == 0x8800:
                                if comprWidth == 128 and comprHeight == 64:
                                    texture = read_ghg_black(
                                        f,
                                        offset=f.tell(),
                                        width=128,
                                        height=64,
                                        name="GHG 0x8800 RGBA"
                                    )
                                elif comprWidth == 64 and comprHeight == 128:
                                    texture = read_ghg_black(
                                        f,
                                        offset=f.tell(),
                                        width=64,
                                        height=128,
                                        name="GHG 0x8800 RGBA"
                                    )
                            elif palleteOffset == 0xA000:
                                if comprWidth == 256 and comprHeight == 128:
                                    
                                    texture = read_ghg_black(
                                        f,
                                        offset=f.tell(),
                                        width=256,
                                        height=128,
                                        name="GHG 0xA000 RGBA"
                                    )
                                elif comprWidth == 128 and comprHeight == 256:
                                    texture = read_ghg_black(
                                        f,
                                        offset=f.tell(),
                                        width=128,
                                        height=256,
                                        name="GHG 0xA000 RGBA"
                                    )
                            elif palleteOffset == 0x9000:
                                if comprWidth == 128 and comprHeight == 128:
                                    texture = read_ghg_black(
                                        f,
                                        offset=f.tell(),
                                        width=128,
                                        height=128,
                                        name="GHG 0x9000 RGBA"
                                    )
                                elif comprWidth == 256 and comprHeight == 64:
                                    texture = read_ghg_black(
                                        f,
                                        offset=f.tell(),
                                        width=256,
                                        height=64,
                                        name="GHG 0x9000 RGBA"
                                    )
                                elif comprWidth == 64 and comprHeight == 256:
                                    texture = read_ghg_black(
                                        f,
                                        offset=f.tell(),
                                        width=64,
                                        height=256,
                                        name="GHG 0x9000 RGBA"
                                    )
                            elif palleteOffset == 0xC000:
                                texture = read_ghg_black(
                                    f,
                                    offset=f.tell(),
                                    width=256,
                                    height=256,
                                    name="GHG 0xC000 RGBA"
                                )
                                
                            elif palleteOffset == 0x80C0:
                                if comprWidth == 32 and comprHeight == 32:
                                    
                                    width=32
                                    height=32
                                    data = f.read(width*height*3)
                                    
                                    pil = Image.frombytes(
                                        "RGB",
                                        (width,height),
                                        data
                                    )
                                    
                                    pil = pil.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
                                    
                                    pil = pil.convert("RGBA")
                                    
                                    rgba = [
                                        c / 255
                                        for pixel in pil.getdata()
                                        for c in pixel
                                    ]
                                    
                                    image = bpy.data.images.new(
                                        name="GHG 0x80C0 RGBA",
                                        width=32,
                                        height=32,
                                        alpha=True
                                    )
                                    
                                    image.pixels.foreach_set(rgba)
                                    image.update()
                                    f.seek(80,1)
                            elif palleteOffset == 0x8300:
                                width=64
                                height=64
                                data = f.read(width*height*3)
                                
                                pil = Image.frombytes(
                                    "RGB",
                                    (width,height),
                                    data
                                )
                                
                                pil = pil.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
                                
                                pil = pil.convert("RGBA")
                                
                                rgba = [
                                    c / 255
                                    for pixel in pil.getdata()
                                    for c in pixel
                                ]
                                
                                image = bpy.data.images.new(
                                    name="GHG 0x8300 RGBA",
                                    width=64,
                                    height=64,
                                    alpha=True
                                )
                                
                                image.pixels.foreach_set(rgba)
                                image.update()
                                f.seek(80,1)
                            elif palleteOffset == 0x9800:
                                if comprWidth == 256 and comprHeight == 128:
                                    width=256
                                    height=128
                                    data = f.read(width*height*3)
                                    
                                    pil = Image.frombytes(
                                        "RGB",
                                        (width,height),
                                        data
                                    )
                                    
                                    pil = pil.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
                                    
                                    pil = pil.convert("RGBA")
                                    
                                    rgba = [
                                        c / 255
                                        for pixel in pil.getdata()
                                        for c in pixel
                                    ]
                                    
                                    image = bpy.data.images.new(
                                        name="GHG 0x9800 RGBA",
                                        width=256,
                                        height=128,
                                        alpha=True
                                    )
                                    
                                    image.pixels.foreach_set(rgba)
                                    image.update()
                                    f.seek(80,1)
                                elif comprWidth == 128 and comprHeight == 256:
                                    width=128
                                    height=256
                                    data = f.read(width*height*3)
                                    
                                    pil = Image.frombytes(
                                        "RGB",
                                        (width,height),
                                        data
                                    )
                                    
                                    pil = pil.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
                                    
                                    pil = pil.convert("RGBA")
                                    
                                    rgba = [
                                        c / 255
                                        for pixel in pil.getdata()
                                        for c in pixel
                                    ]
                                    
                                    image = bpy.data.images.new(
                                        name="GHG 0x9800 RGBA",
                                        width=128,
                                        height=256,
                                        alpha=True
                                    )
                                    
                                    image.pixels.foreach_set(rgba)
                                    image.update()
                                    f.seek(80,1)
                        elif type5 == 3:
                            if palleteOffset == 0x8100:
                                texture = read_ghg_rgba(
                                    f,
                                    offset=f.tell(),
                                    width=32,
                                    height=32,
                                    name="GHG 0x8100 RGBA"
                                )
                            elif palleteOffset == 0x8400:
                                texture = read_ghg_rgba(
                                    f,
                                    offset=f.tell(),
                                    width=64,
                                    height=64,
                                    name="GHG 0x8400 RGBA"
                                )
                            elif palleteOffset == 0x8600:
                                if comprWidth == 64 and comprHeight == 128:
                                    width=64
                                    height=128
                                    data = f.read(width*height*3)
                                    
                                    pil = Image.frombytes(
                                        "RGB",
                                        (width,height),
                                        data
                                    )
                                    
                                    pil = pil.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
                                    
                                    pil = pil.convert("RGBA")
                                    
                                    rgba = [
                                        c / 255
                                        for pixel in pil.getdata()
                                        for c in pixel
                                    ]
                                    
                                    image = bpy.data.images.new(
                                        name="GHG 0x8600 RGBA",
                                        width=64,
                                        height=128,
                                        alpha=True
                                    )
                                    
                                    image.pixels.foreach_set(rgba)
                                    image.update()
                                    f.seek(80,1)
                                elif comprWidth == 128 and comprHeight == 64:
                                    width=128
                                    height=64
                                    data = f.read(width*height*3)
                                    
                                    pil = Image.frombytes(
                                        "RGB",
                                        (width,height),
                                        data
                                    )
                                    
                                    pil = pil.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
                                    
                                    pil = pil.convert("RGBA")
                                    
                                    rgba = [
                                        c / 255
                                        for pixel in pil.getdata()
                                        for c in pixel
                                    ]
                                    
                                    image = bpy.data.images.new(
                                        name="GHG 0x8600 RGBA",
                                        width=128,
                                        height=64,
                                        alpha=True
                                    )
                                    
                                    image.pixels.foreach_set(rgba)
                                    image.update()
                                    f.seek(80,1)
                            elif palleteOffset == 0x8800:
                                if comprWidth == 128 and comprHeight == 64:
                                    texture = read_ghg_rgba(
                                        f,
                                        offset=f.tell(),
                                        width=128,
                                        height=64,
                                        name="GHG 0x8800 RGBA"
                                    )
                                elif comprWidth == 64 and comprHeight == 128:
                                    texture = read_ghg_rgba(
                                        f,
                                        offset=f.tell(),
                                        width=64,
                                        height=128,
                                        name="GHG 0x8800 RGBA"
                                    )
                            elif palleteOffset == 0xA000:
                                if comprWidth == 256 and comprHeight == 128:
                                    
                                    texture = read_ghg_rgba(
                                        f,
                                        offset=f.tell(),
                                        width=256,
                                        height=128,
                                        name="GHG 0xA000 RGBA"
                                    )
                                elif comprWidth == 128 and comprHeight == 256:
                                    texture = read_ghg_rgba(
                                        f,
                                        offset=f.tell(),
                                        width=128,
                                        height=256,
                                        name="GHG 0xA000 RGBA"
                                    )
                            elif palleteOffset == 0x9000:
                                if comprWidth == 128 and comprHeight == 128:
                                    texture = read_ghg_rgba(
                                        f,
                                        offset=f.tell(),
                                        width=128,
                                        height=128,
                                        name="GHG 0x9000 RGBA"
                                    )
                                elif comprWidth == 256 and comprHeight == 64:
                                    texture = read_ghg_rgba(
                                        f,
                                        offset=f.tell(),
                                        width=256,
                                        height=64,
                                        name="GHG 0x9000 RGBA"
                                    )
                                elif comprWidth == 64 and comprHeight == 256:
                                    texture = read_ghg_rgba(
                                        f,
                                        offset=f.tell(),
                                        width=64,
                                        height=256,
                                        name="GHG 0x9000 RGBA"
                                    )
                            elif palleteOffset == 0xC000:
                                texture = read_ghg_rgba(
                                    f,
                                    offset=f.tell(),
                                    width=256,
                                    height=256,
                                    name="GHG 0xC000 RGBA"
                                )
                                
                            elif palleteOffset == 0x80C0:
                                if comprWidth == 32 and comprHeight == 32:
                                    
                                    width=32
                                    height=32
                                    data = f.read(width*height*3)
                                    
                                    pil = Image.frombytes(
                                        "RGB",
                                        (width,height),
                                        data
                                    )
                                    
                                    pil = pil.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
                                    
                                    pil = pil.convert("RGBA")
                                    
                                    rgba = [
                                        c / 255
                                        for pixel in pil.getdata()
                                        for c in pixel
                                    ]
                                    
                                    image = bpy.data.images.new(
                                        name="GHG 0x80C0 RGBA",
                                        width=32,
                                        height=32,
                                        alpha=True
                                    )
                                    
                                    image.pixels.foreach_set(rgba)
                                    image.update()
                                    f.seek(80,1)
                            elif palleteOffset == 0x8300:
                                width=64
                                height=64
                                data = f.read(width*height*3)
                                
                                pil = Image.frombytes(
                                    "RGB",
                                    (width,height),
                                    data
                                )
                                
                                pil = pil.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
                                
                                pil = pil.convert("RGBA")
                                
                                rgba = [
                                    c / 255
                                    for pixel in pil.getdata()
                                    for c in pixel
                                ]
                                
                                image = bpy.data.images.new(
                                    name="GHG 0x8300 RGBA",
                                    width=64,
                                    height=64,
                                    alpha=True
                                )
                                
                                image.pixels.foreach_set(rgba)
                                image.update()
                                f.seek(80,1)
                            elif palleteOffset == 0x9800:
                                if comprWidth == 256 and comprHeight == 128:
                                    width=256
                                    height=128
                                    data = f.read(width*height*3)
                                    
                                    pil = Image.frombytes(
                                        "RGB",
                                        (width,height),
                                        data
                                    )
                                    
                                    pil = pil.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
                                    
                                    pil = pil.convert("RGBA")
                                    
                                    rgba = [
                                        c / 255
                                        for pixel in pil.getdata()
                                        for c in pixel
                                    ]
                                    
                                    image = bpy.data.images.new(
                                        name="GHG 0x9800 RGBA",
                                        width=256,
                                        height=128,
                                        alpha=True
                                    )
                                    
                                    image.pixels.foreach_set(rgba)
                                    image.update()
                                    f.seek(80,1)
                                elif comprWidth == 128 and comprHeight == 256:
                                    width=128
                                    height=256
                                    data = f.read(width*height*3)
                                    
                                    pil = Image.frombytes(
                                        "RGB",
                                        (width,height),
                                        data
                                    )
                                    
                                    pil = pil.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
                                    
                                    pil = pil.convert("RGBA")
                                    
                                    rgba = [
                                        c / 255
                                        for pixel in pil.getdata()
                                        for c in pixel
                                    ]
                                    
                                    image = bpy.data.images.new(
                                        name="GHG 0x9800 RGBA",
                                        width=128,
                                        height=256,
                                        alpha=True
                                    )
                                    
                                    image.pixels.foreach_set(rgba)
                                    image.update()
                                    f.seek(80,1)
                    else:
                        if type5 == 2:
                            if palleteOffset == 0x8600:
                                if comprWidth == 64 and comprHeight == 128:
                                    image_test = bpy.data.images.new(name="GHG Image 0x8600", width=64, height=128, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 64*y
                                    def drawPixel(x,y, R,G,B):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                    for x in range(128):
                                        for y in range(64):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            drawPixel(y,x,r*0,g*0,b*0)
                                    f.seek(80,1)
                                elif comprWidth == 128 and comprHeight == 64:
                                    image_test = bpy.data.images.new(name="GHG Image 0x8600", width=128, height=64, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 128*y
                                    def drawPixel(x,y, R,G,B):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                    for x in range(64):
                                        for y in range(128):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            drawPixel(y,x,r*0,g*0,b*0)
                                    f.seek(80,1)
                            elif palleteOffset == 0x8800:
                                if comprWidth == 128 and comprHeight == 64:
                                    image_test = bpy.data.images.new(name="GHG Image 0x8800", width=128, height=64, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 128*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(64):
                                        for y in range(128):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r*0,g*0,b*0,1)
                                    f.seek(80,1)
                                elif comprWidth == 64 and comprHeight == 128:
                                    image_test = bpy.data.images.new(name="GHG Image 0x8800", width=64, height=128, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 64*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(128):
                                        for y in range(64):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r*0,g*0,b*0,1)
                                    f.seek(80,1)
                            elif palleteOffset == 0x9000:
                                if comprWidth == 128 and comprHeight == 128:
                                    image_test = bpy.data.images.new(name="GHG Image 0x9000", width=128, height=128, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 128*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(128):
                                        for y in range(128):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r*0,g*0,b*0,1)
                                    f.seek(80,1)
                                elif comprWidth == 256 and comprHeight == 64:
                                    image_test = bpy.data.images.new(name="GHG Image 0x9000", width=256, height=64, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 256*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(64):
                                        for y in range(256):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r*0,g*0,b*0,1)
                                    f.seek(80,1)
                                elif comprWidth == 64 and comprHeight == 256:
                                    image_test = bpy.data.images.new(name="GHG Image 0x9000", width=64, height=256, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 64*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(256):
                                        for y in range(64):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r*0,g*0,b*0,1)
                                    f.seek(80,1)
                            elif palleteOffset == 0x9800:
                                if comprWidth == 256 and comprHeight == 128:
                                    image_test = bpy.data.images.new(name="GHG Image 0x9800", width=256, height=128, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 256*y
                                    def drawPixel(x,y, R,G,B):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                    for x in range(128):
                                        for y in range(256):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            drawPixel(y,x,r*0,g*0,b*0)
                                    f.seek(80,1)
                                elif comprWidth == 128 and comprHeight == 256:
                                    image_test = bpy.data.images.new(name="GHG Image 0x9800", width=128, height=256, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 128*y
                                    def drawPixel(x,y, R,G,B):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                    for x in range(256):
                                        for y in range(128):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            drawPixel(y,xr*0,g*0,b*0)
                                    f.seek(80,1)
                            elif palleteOffset == 0xA000:
                                if comprWidth == 256 and comprHeight == 128:
                                    image_test = bpy.data.images.new(name="GHG Image 0xA000", width=256, height=128, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 256*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(128):
                                        for y in range(256):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r*0,g*0,b*0,1)
                                    f.seek(80,1)
                                elif comprWidth == 128 and comprHeight == 256:
                                    image_test = bpy.data.images.new(name="GHG Image 0xA000", width=128, height=256, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 128*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(256):
                                        for y in range(128):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r*0,g*0,b*0,1)
                                    f.seek(80,1)
                            elif palleteOffset == 0x8100:
                                if comprWidth == 32 and comprHeight == 32:
                                    image_test = bpy.data.images.new(name="GHG Image 0x8100", width=32, height=32, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 32*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(32):
                                        for y in range(32):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r*0,g*0,b*0,1)
                                    f.seek(80,1)
                            elif palleteOffset == 0x8400:
                                if comprWidth == 64 and comprHeight == 64:
                                    image_test = bpy.data.images.new(name="GHG Image 0x8400", width=64, height=64, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 64*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(64):
                                        for y in range(64):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r*0,g*0,b*0,1)
                                    f.seek(80,1)
                            elif palleteOffset == 0xC000:
                                if comprWidth == 256 and comprHeight == 256:
                                    image_test = bpy.data.images.new(name="GHG Image 0xC000", width=256, height=256, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 256*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(256):
                                        for y in range(256):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r*0,g*0,b*0,1)
                                    f.seek(80,1)
                            elif palleteOffset == 0x80C0:
                                if comprWidth == 32 and comprHeight == 32:
                                    image_test = bpy.data.images.new(name="GHG Image 0x80C0", width=32, height=32, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 32*y
                                    def drawPixel(x,y, R,G,B):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                    for x in range(32):
                                        for y in range(32):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            drawPixel(y,x,r*0,g*0,b*0)
                                    f.seek(80,1)
                            elif palleteOffset == 0x8300:
                                if comprWidth == 64 and comprHeight == 64:
                                    image_test = bpy.data.images.new(name="GHG Image 0x8300", width=64, height=64, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 64*y
                                    def drawPixel(x,y, R,G,B):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                    for x in range(64):
                                        for y in range(64):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            drawPixel(y,x,r*0,g*0,b*0)
                                    f.seek(80,1)
                        elif type5 == 3:
                            if palleteOffset == 0x8600:
                                if comprWidth == 64 and comprHeight == 128:
                                    image_test = bpy.data.images.new(name="GHG Image 0x8600", width=64, height=128, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 64*y
                                    def drawPixel(x,y, R,G,B):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                    for x in range(128):
                                        for y in range(64):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            drawPixel(y,x,r,g,b)
                                    f.seek(80,1)
                                elif comprWidth == 128 and comprHeight == 64:
                                    image_test = bpy.data.images.new(name="GHG Image 0x8600", width=128, height=64, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 128*y
                                    def drawPixel(x,y, R,G,B):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                    for x in range(64):
                                        for y in range(128):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            drawPixel(y,x,r,g,b)
                                    f.seek(80,1)
                            elif palleteOffset == 0x8800:
                                if comprWidth == 128 and comprHeight == 64:
                                    image_test = bpy.data.images.new(name="GHG Image 0x8800", width=128, height=64, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 128*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(64):
                                        for y in range(128):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r,g,b,a)
                                    f.seek(80,1)
                                elif comprWidth == 64 and comprHeight == 128:
                                    image_test = bpy.data.images.new(name="GHG Image 0x8800", width=64, height=128, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 64*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(128):
                                        for y in range(64):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r,g,b,a)
                                    f.seek(80,1)
                            elif palleteOffset == 0x9000:
                                if comprWidth == 128 and comprHeight == 128:
                                    image_test = bpy.data.images.new(name="GHG Image 0x9000", width=128, height=128, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 128*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(128):
                                        for y in range(128):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r,g,b,a)
                                    f.seek(80,1)
                                elif comprWidth == 256 and comprHeight == 64:
                                    image_test = bpy.data.images.new(name="GHG Image 0x9000", width=256, height=64, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 256*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(64):
                                        for y in range(256):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r,g,b,a)
                                    f.seek(80,1)
                                elif comprWidth == 64 and comprHeight == 256:
                                    image_test = bpy.data.images.new(name="GHG Image 0x9000", width=64, height=256, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 64*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(256):
                                        for y in range(64):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r,g,b,a)
                                    f.seek(80,1)
                            elif palleteOffset == 0x9800:
                                if comprWidth == 256 and comprHeight == 128:
                                    image_test = bpy.data.images.new(name="GHG Image 0x9800", width=256, height=128, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 256*y
                                    def drawPixel(x,y, R,G,B):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                    for x in range(128):
                                        for y in range(256):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            drawPixel(y,x,r,g,b)
                                    f.seek(80,1)
                                elif comprWidth == 128 and comprHeight == 256:
                                    image_test = bpy.data.images.new(name="GHG Image 0x9800", width=128, height=256, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 128*y
                                    def drawPixel(x,y, R,G,B):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                    for x in range(256):
                                        for y in range(128):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            drawPixel(y,x,r,g,b)
                                    f.seek(80,1)
                            elif palleteOffset == 0xA000:
                                if comprWidth == 256 and comprHeight == 128:
                                    image_test = bpy.data.images.new(name="GHG Image 0xA000", width=256, height=128, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 256*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(128):
                                        for y in range(256):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r,g,b,a)
                                    f.seek(80,1)
                                elif comprWidth == 128 and comprHeight == 256:
                                    image_test = bpy.data.images.new(name="GHG Image 0xA000", width=128, height=256, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 128*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(256):
                                        for y in range(128):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r,g,b,a)
                                    f.seek(80,1)
                            elif palleteOffset == 0x8100:
                                if comprWidth == 32 and comprHeight == 32:
                                    image_test = bpy.data.images.new(name="GHG Image 0x8100", width=32, height=32, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 32*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(32):
                                        for y in range(32):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r,g,b,a)
                                    f.seek(80,1)
                            elif palleteOffset == 0x8400:
                                if comprWidth == 64 and comprHeight == 64:
                                    image_test = bpy.data.images.new(name="GHG Image 0x8400", width=64, height=64, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 64*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(64):
                                        for y in range(64):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r,g,b,a)
                                    f.seek(80,1)
                            elif palleteOffset == 0xC000:
                                if comprWidth == 256 and comprHeight == 256:
                                    image_test = bpy.data.images.new(name="GHG Image 0xC000", width=256, height=256, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 256*y
                                    def drawPixel(x,y, R,G,B,A):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                        image_test.pixels[pixelNumber+3] = A
                                    for x in range(256):
                                        for y in range(256):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            a = unpack("B", f.read(1))[0]/127
                                            drawPixel(y,x,r,g,b,a)
                                    f.seek(80,1)
                            elif palleteOffset == 0x80C0:
                                if comprWidth == 32 and comprHeight == 32:
                                    image_test = bpy.data.images.new(name="GHG Image 0x80C0", width=32, height=32, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 32*y
                                    def drawPixel(x,y, R,G,B):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                    for x in range(32):
                                        for y in range(32):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            drawPixel(y,x,r,g,b)
                                    f.seek(80,1)
                            elif palleteOffset == 0x8300:
                                if comprWidth == 64 and comprHeight == 64:
                                    image_test = bpy.data.images.new(name="GHG Image 0x8300", width=64, height=64, alpha=True)
                                    num_Pixels = len(image_test.pixels)
                                    def grid(x,y):
                                        return x + 64*y
                                    def drawPixel(x,y, R,G,B):
                                        pixelNumber = grid(x,y) * 4

                                        image_test.pixels[pixelNumber] = R
                                        image_test.pixels[pixelNumber+1] = G
                                        image_test.pixels[pixelNumber+2] = B
                                    for x in range(64):
                                        for y in range(64):
                                            r = unpack("B", f.read(1))[0]/255
                                            g = unpack("B", f.read(1))[0]/255
                                            b = unpack("B", f.read(1))[0]/255
                                            drawPixel(y,x,r,g,b)
                                    f.seek(80,1)

            f.seek(0)
            f.seek(MaterialEntrySize1,0)
            for i in range(MaterialCount):
                MaterialEntrySizeList1 = unpack("<I", f.read(4))[0]
                matsizelists.append([MaterialEntrySizeList1])
            for i, matL in enumerate(matsizelists):
                f.seek(matL[0],0)
                f.seek(288,1)
                matFlg = unpack("<I", f.read(4))[0]
                RNDRSTREAMrs = unpack("<I", f.read(4))[0]
                f.seek(28,1)
                AnimatedRed = unpack("<I", f.read(4))[0]
                AnimatedGreen = unpack("<I", f.read(4))[0]
                AnimatedBlue = unpack("<I", f.read(4))[0]
                f.seek(4,1)
                matFlg2 = unpack("<I", f.read(4))[0]
                f.seek(4,1)
                VARIPTR = unpack("<I", f.read(4))[0]
                snext = unpack("<I", f.read(4))[0]
                slast = unpack("<I", f.read(4))[0]
                next1 = unpack("<I", f.read(4))[0]
                attrib = unpack("<f", f.read(4))[0]
                matFlg3 = unpack("<I", f.read(4))[0]
                ambientR = unpack("<f", f.read(4))[0]
                ambientG = unpack("<f", f.read(4))[0]
                ambientB = unpack("<f", f.read(4))[0]
                diffuseR = unpack("<f", f.read(4))[0]
                diffuseG = unpack("<f", f.read(4))[0]
                diffuseB = unpack("<f", f.read(4))[0]
                fx1 = unpack("<f", f.read(4))[0]
                fx2 = unpack("<f", f.read(4))[0]
                fx3 = unpack("<f", f.read(4))[0]
                fx4 = unpack("<f", f.read(4))[0]
                power = unpack("<f", f.read(4))[0]
                allpha = unpack("<f", f.read(4))[0]
                tid = unpack("<I", f.read(4))[0]
                mid = unpack("<I", f.read(4))[0]
                k = unpack("<H", f.read(2))[0]
                L = unpack("B", f.read(1))[0]
                uvanmmode = unpack("B", f.read(1))[0]
                du = unpack("<f", f.read(4))[0]
                dv = unpack("<f", f.read(4))[0]
                su = unpack("<f", f.read(4))[0]
                sv = unpack("<f", f.read(4))[0]
                multi_next = unpack("<I", f.read(4))[0]
                contt = unpack("B", f.read(1))[0]
                fxid = unpack("B", f.read(1))[0]
                specialid = unpack("B", f.read(1))[0]
                pad01 = unpack("B", f.read(1))[0]
                pad02 = unpack("B", f.read(1))[0]
                pad03 = unpack("B", f.read(1))[0]
                pad04 = unpack("B", f.read(1))[0]
                pad05 = unpack("B", f.read(1))[0]
                pad06 = unpack("B", f.read(1))[0]
                pad07 = unpack("B", f.read(1))[0]
                pad08 = unpack("B", f.read(1))[0]
                pad09 = unpack("B", f.read(1))[0]
                diffusesR.append(min(diffuseR,1))
                diffusesG.append(min(diffuseG,1))
                diffusesB.append(min(diffuseB,1))
                diffusesA.append(min(allpha,1))
                brightnessMaterials.append(min(power,1))
                materials.append([diffusesR, diffusesG, diffusesB, diffusesA])
            ntbl_buffer = bio(f.read(NamedtableLength1))
            name_i = 0
            while 1:
                name = fetch_cstr(ntbl_buffer).decode('ascii')
                if not name: break
                name_i+=1
            f.seek(0)
            f.seek(RotSclBoneEntrySize1,0)
            for i in range(BoneCount):
                m = unpack("<12f", f.read(48))
                matrix = mathutils.Matrix((
                    (m[0], m[1], m[2], m[3]),
                    (m[4], m[5], m[6], m[7]),
                    (m[8], m[9], m[10], m[11]),
                    (0.0,0.0,0.0,1.0)))
                    
                f.seek(16,1)
                    
                bdiv4_v00 = unpack("<f", f.read(4))[0]
                bdiv4_v04 = unpack("<f", f.read(4))[0]
                bdiv4_v08 = unpack("<f", f.read(4))[0]
                matrix.translation = (bdiv4_v00,bdiv4_v04,bdiv4_v08)
                f.seek(4,1)
                bone_parent,=unpack("b", f.read(1))
                bone_parentlist.append(bone_parent)

                name_offset,=unpack("<I", f.read(4))
                f.seek(11,1)
                try:
                    ntbl_buffer.seek(name_offset-1)
                except:
                    ValueError

                if i == 0:
                    ObjectBoneMatrix.append(None)
                    continue
                ObjectBoneMatrix.append(matrix)
            f.seek(0)
            f.seek(PosBoneEntrySize1,0)
            for i in range(BoneCount):
                ScaleX = unpack("<f", f.read(4))[0]
                rotationz = unpack("<f", f.read(4))[0]
                rotationy = unpack("<f", f.read(4))[0]
                null1 = unpack("<f", f.read(4))[0]
                nrotationz = unpack("<f", f.read(4))[0]
                ScaleY = unpack("<f", f.read(4))[0]
                rotationx = unpack("<f", f.read(4))[0]
                nrotationy = unpack("<f", f.read(4))[0]
                null2 = unpack("<f", f.read(4))[0]
                nrotationx = unpack("<f", f.read(4))[0]
                ScaleZ = unpack("<f", f.read(4))[0]
                null3 = unpack("<f", f.read(4))[0]
                posx = -unpack("<f", f.read(4))[0]
                posy = -unpack("<f", f.read(4))[0]
                posz = -unpack("<f", f.read(4))[0]
                ScaleW = unpack("<f", f.read(4))[0]
                m1 = ([ScaleX,rotationz,rotationy,null1])
                m2 = ([nrotationz,ScaleY,rotationx,nrotationy])
                m3 = ([null2,nrotationx,ScaleZ,null3])
                m4 = ([posx,posy,posz,ScaleW])

                matrix = mathutils.Matrix([m1,m3,m2,m4]).inverted().to_3x3().transposed()
                bone_name = fetch_cstr(ntbl_buffer).decode('ascii')
                bone_names.append(bone_name)

                matrix = matrix.to_4x4()

                matrix[0][3]
                matrix[1][3]
                matrix[2][3]

                matrixPose.append(matrix.copy())

                bone = skel.edit_bones.new(bone_name)

                bone_indices[i] = bone.name
                
                
                bone.tail = mathutils.Vector([0,0,0.03])
                
                bone.head = ([
                    posx,
                    posy,
                    posz,
                ])
                
                bone.length = -0.03
                
                bone.transform(matrix)

                if i == 0:
                    PoseBoneMatrix.append(None)
                    continue

                posemat = matrix.to_4x4()

                posemat.translation = mathutils.Vector((
                    posx, posy, posz))
                PoseBoneMatrix.append(posemat)
            for bone_id, bone_parent in enumerate(bone_parentlist):
                if bone_parent < 0: continue # root bone is set to -1
                skel.edit_bones[bone_id].parent = skel.edit_bones[bone_parent]
            bpy.ops.object.mode_set(mode = 'OBJECT')

            FinalBoneMatrix = [None] * BoneCount

            for i in range(1, BoneCount):
                objmat = ObjectBoneMatrix[i].copy()
                posemat = PoseBoneMatrix[i].copy()

                FinalBoneMatrix[i] = objmat @ posemat

            if uvanimSize1 == 0:
                pass
            elif uvanimSize1 != 0:
                f.seek(uvanimSize1,0)
                if uvanimcount == 1:
                    uvsize01 = unpack("<I", f.read(4))[0]
                    if uvsize01 == 0:
                        uvsize02 = unpack("<I", f.read(4))[0]
                        if uvsize02 == 0:
                            uvsize03 = unpack("<I", f.read(4))[0]
                            uvcount = unpack("<I", f.read(4))[0]
                            uvend = uvsize03 + (uvcount*2)
                            f.seek(uvsize03, 0)
                            
                            
                            while f.tell() < uvend:
                                uvidx = unpack("<H", f.read(2))[0]
                                
                                    

                
            f.seek(0)
            Chunks = f.read()
            f.seek(0)

            weightIDX=0

            blend_offset = 0

            max_index = -1
            
            while f.tell() < len(Chunks):
                Chunk = f.read(4)
                if Chunk == b"\x03\x01\x00\x01":
                    f.seek(2,1)
                    vertexCount2 = unpack("B", f.read(1))[0]
                    flag_2 = unpack("B", f.read(1))[0]
                    if flag_2 == 0x6C:
                        if vertexCount2 == 0:
                            pass
                        elif vertexCount2 == 1:
                            pass
                        elif vertexCount2 == 2:
                            pass
                        elif vertexCount2:
                            if MaterialCount == 0:
                                pass
                            elif MaterialCount == 1:
                                for j in range(vertexCount2):
                                    vx = unpack("<f", f.read(4))[0]
                                    vy = unpack("<f", f.read(4))[0]
                                    vz = unpack("<f", f.read(4))[0]
                                    type4 = unpack("B", f.read(1))[0]==False
                                    value1a = unpack("B", f.read(1))[0]
                                    normalZ_ = unpack("<h", f.read(2))[0]
                                    static_vx = round(vx,3)
                                    static_vy = round(vy,3)
                                    static_vz = round(vz,3)
                                    
                                    vertices.append([static_vx,static_vz,static_vy])
                                    fa+=1
                                    fb+=1
                                    fc+=1
                                    if type4 > 0:
                                        faces.append([abs(j+j+type4-type4-1+fa-j-j-1+j%2),abs(j-j+type4-type4+1+fb-2-1+j-j-j%2),abs(j+type4-type4+fc-j+2-4)])
                                offset1 = unpack("<H", f.read(2))[0]
                                if offset1 == 1:
                                    f.seek(4,1)
                                    uvcount = unpack("B", f.read(1))[0]
                                    uvflg = unpack("B", f.read(1))[0]
                                    if uvflg == 0x6D:
                                        for i in range(uvcount):
                                            uvx = unpack("<h", f.read(2))[0]/4096
                                            uvy = unpack("<h", f.read(2))[0]/4096
                                            f.seek(4,1)
                                            uvs.append([uvx,-uvy])
                                        offset2 = unpack("<H", f.read(2))[0]
                                        if offset2 == 0:
                                            f.seek(4,1)
                                            vcolcount = unpack("B", f.read(1))[0]
                                            vcolflg = unpack("B", f.read(1))[0]
                                            if vcolflg == 0x6E:
                                                for i in range(vcolcount):
                                                    r = unpack("B", f.read(1))[0]/127
                                                    g = unpack("B", f.read(1))[0]/127
                                                    b = unpack("B", f.read(1))[0]/127
                                                    a = unpack("B", f.read(1))[0]/127
                                                    vcols.append([r,g,b,a])
                            elif MaterialCount != 0:
                                for j in range(vertexCount2):
                                    vx = unpack("<f", f.read(4))[0]
                                    vy = unpack("<f", f.read(4))[0]
                                    vz = unpack("<f", f.read(4))[0]
                                    type4 = unpack("B", f.read(1))[0]==False
                                    value1a = unpack("B", f.read(1))[0]
                                    normalZ_ = unpack("<h", f.read(2))[0]
                                    static_vx = round(vx,3)
                                    static_vy = round(vy,3)
                                    static_vz = round(vz,3)
                                    
                                    vertices.append([static_vx,static_vz,static_vy])
                                    weights1,=[j]
                                    fa+=1
                                    fb+=1
                                    fc+=1
                                    if type4 > 0:
                                        faces.append([abs(j+j+type4-type4-1+fa-j-j-1+j%2),abs(j-j+type4-type4+1+fb-2-1+j-j-j%2),abs(j+type4-type4+fc-j+2-4)])
                                                                
                                        
                elif Chunk == b"\x04\x02\x00\x01":
                    f.seek(2,1)
                    vertexCount2a = unpack("B", f.read(1))[0]//2
                    flag_2a = unpack("B", f.read(1))[0]
                    if flag_2a == 0x6C:
                        if vertexCount2a == 0:
                            pass
                        elif vertexCount2a == 1:
                            pass
                        elif vertexCount2a == 2:
                            pass
                        elif vertexCount2a:
                            if MaterialCount == 0:
                                pass
                            elif MaterialCount == 1:#
                                for j in range(vertexCount2a):
                                    vxa = unpack("<f", f.read(4))[0]
                                    vya = unpack("<f", f.read(4))[0]
                                    vza = unpack("<f", f.read(4))[0]
                                    brightness = unpack("<f", f.read(4))[0]
                                    uvx3a = unpack("<f", f.read(4))[0]
                                    uvy3a = unpack("<f", f.read(4))[0]
                                    unk3a = unpack("<f", f.read(4))[0]
                                    type4a = unpack("B", f.read(1))[0]==False
                                    value1aa = unpack("B", f.read(1))[0]
                                    normalZa_ = unpack("<h", f.read(2))[0]
                                    static_vxa = round(vxa,3)
                                    static_vya = round(vya,3)
                                    static_vza = round(vza,3)
                                    
                                    
                                    vertices3.append([static_vxa,static_vza,static_vya])
                                    uvs3.append([uvx3a,-uvy3a])
                                    faa+=1
                                    fba+=1
                                    fca+=1
                                    if type4a > 0:
                                        faces3.append([abs(j+j+type4a-type4a-1+faa-j-j-1+j%2),abs(j-j+type4a-type4a+1+fba-2-1+j-j-j%2),abs(j+type4a-type4a+fca-j+2-4)])
                            elif MaterialCount != 0:#
                                for j in range(vertexCount2a):
                                    vxa = unpack("<f", f.read(4))[0]
                                    vya = unpack("<f", f.read(4))[0]
                                    vza = unpack("<f", f.read(4))[0]
                                    brightness = unpack("<f", f.read(4))[0]
                                    uvx3a = unpack("<f", f.read(4))[0]
                                    uvy3a = unpack("<f", f.read(4))[0]
                                    unk3a = unpack("<f", f.read(4))[0]
                                    type4a = unpack("B", f.read(1))[0]==False
                                    value1aa = unpack("B", f.read(1))[0]
                                    normalZa_ = unpack("<h", f.read(2))[0]
                                    static_vxa = round(vxa,3)
                                    static_vya = round(vya,3)
                                    static_vza = round(vza,3)
                                    
                                    
                                    vertices3.append([static_vxa,static_vza,static_vya])
                                    uvs3.append([uvx3a,-uvy3a])
                                    faa+=1
                                    fba+=1
                                    fca+=1
                                    if type4a > 0:
                                        faces3.append([abs(j+j+type4a-type4a-1+faa-j-j-1+j%2),abs(j-j+type4a-type4a+1+fba-2-1+j-j-j%2),abs(j+type4a-type4a+fca-j+2-4)])

            f.seek(0)
            if MaterialCount == 0:
                pass
            elif MaterialCount == 1:
                
                data = f.read()

                # Find 0x03020001 vertex blocks
                signature = b"\x03\x02\x00\x01\x03\x80"

                found = 0
                count = 0

                while True:

                    offset = data.find(signature, found)

                    if offset == -1:
                        break

                    f.seek(offset + 6)

                    onetest = f.read(1)[0]
                    twotest = f.read(1)[0]

                    found = f.tell()

                    # Original QuickBMS conditions
                    if twotest == 109 and found % 4 == 0:

                        nuv = onetest // 2

                        minimum = count
                        count += nuv
                        maximum = count

                        blocks.append(
                            (minimum, maximum, nuv, found)
                        )

                # Read vertices and faces
                for minimum, maximum, nuv, loc in blocks:

                    f.seek(loc)

                    # 0x03020001 vertices
                    for i in range(nuv):

                        x, y, z = struct.unpack(
                            "<3h", f.read(6)
                        )
                        
                        fnz = struct.unpack(
                            "<h", f.read(2)
                        )[0] / 4096.0
                        
                        
                        uvx, uvy = struct.unpack("<2h", f.read(4))

                        x1=x
                        y1=y
                        z1=z

                        x1/=4096
                        y1/=4096
                        z1/=4096

                        ux1=uvx
                        uy1=uvy


                        ux1/=4096
                        uy1/=4096
                        
                        

                        # Remaining vertex data
                        f.seek(4, 1)

                        vertices3a.append((round(float(x1),4), round(float(z1),4), round(float(y1),4)))
                        
                        uvs3a.append((round(float(ux1),4), round(float(-uy1),4)))
                        
                        vnz_z.append(round(fnz,4))
                    offset1aaa = f.read(4)
                    if offset1aaa == b"\x03\x01\x00\x01":
                        offset2aaa = f.read(4)
                        if offset2aaa == b"\x01\x00\x00\x05":
                            f.seek(4,1)
                            triangleXScale = unpack("<f", f.read(4))[0]
                            triangleYScale = unpack("<f", f.read(4))[0]
                            triangleZScale = unpack("<f", f.read(4))[0]
                            triangleWScale = unpack("<f", f.read(4))[0]
                            sx = 65536/ triangleXScale if triangleXScale else 1
                            sy = 65536/ triangleYScale if triangleYScale else 1
                            sz = 65536/ triangleZScale if triangleZScale else 1
                            for i in range(minimum, maximum):
                                x, z, y = vertices3a[i]
                                
                                vertices3a[i] = (
                                    x * sx,
                                    z * sz,
                                    y * sy
                                    
                                )
                                        
                    weightoffset = data.find(b"\x05\xC0",f.tell())
                    
                    if weightoffset != -1:
                        f.seek(weightoffset+2)
                        
                        weightcount = unpack("B", f.read(1))[0]
                        weightflag = unpack("B", f.read(1))[0]
                        if weightflag == 0x6E:
                            for i in range(weightcount):
                                w1 = unpack("B", f.read(1))[0]
                                w2 = unpack("B", f.read(1))[0]
                                w3 = unpack("B", f.read(1))[0]
                                null = unpack("B", f.read(1))[0]*0

                                w1/=255
                                w2/=255
                                w3/=255
                                    
                                    
                                    
                                
                                    
                                weights3a.append([w1,w2,w3])

                                
                                     
                                
                    # 0x803F83C0 faces
                    offsetset = data.find(
                        b"\x80\x3F\x83\xC0",
                        f.tell()
                    )

                    if offsetset == -1:
                        continue

                    f.seek(offsetset + 4)

                    uu = f.read(1)[0]
                    un = f.read(1)[0]

                    indices = []
                    flags = []

                    for i in range(uu * 4):

                        value = f.read(1)[0]

                        if value > 127:
                            index = (value - 128) // 3
                            flag = 128
                        else:
                            index = value // 3
                            flag = 0

                        indices.append(index)
                        flags.append(flag)

                    # Original face combinations
                    hhhggg = maximum - 1

                    for i in range(len(indices) - 2):

                        a = indices[i] + minimum
                        b = indices[i + 1] + minimum
                        c = indices[i + 2] + minimum

                        if max(a, b, c) > hhhggg:
                            continue

                        if flags[i + 2] != 128:

                            faces3a.append((a, b, c))

            elif MaterialCount != 0:
                
                data = f.read()

                # Find 0x03020001 vertex blocks
                signature = b"\x03\x02\x00\x01\x03\x80"

                found = 0
                count = 0

                while True:

                    offset = data.find(signature, found)

                    if offset == -1:
                        break

                    f.seek(offset + 6)

                    onetest = f.read(1)[0]
                    twotest = f.read(1)[0]

                    found = f.tell()

                    # Original QuickBMS conditions
                    if twotest == 109 and found % 4 == 0:

                        nuv = onetest // 2

                        minimum = count
                        count += nuv
                        maximum = count

                        blocks.append(
                            (minimum, maximum, nuv, found)
                        )

                # Read vertices and faces
                for minimum, maximum, nuv, loc in blocks:

                    f.seek(loc)

                    # 0x03020001 vertices
                    for i in range(nuv):

                        x, y, z = struct.unpack(
                            "<3h", f.read(6)
                        )
                        
                        fnz = struct.unpack(
                            "<h", f.read(2)
                        )[0] / 4096.0
                        
                        
                        uvx, uvy = struct.unpack("<2h", f.read(4))

                        x1=x
                        y1=y
                        z1=z

                        x1/=4096
                        y1/=4096
                        z1/=4096

                        ux1=uvx
                        uy1=uvy


                        ux1/=4096
                        uy1/=4096
                        
                        

                        # Remaining vertex data
                        f.seek(4, 1)

                        vertices3a.append((round(float(x1),4), round(float(z1),4), round(float(y1),4)))
                        
                        uvs3a.append((round(float(ux1),4), round(float(-uy1),4)))
                        
                        vnz_z.append(round(fnz,4))
                    offset1aaa = f.read(4)
                    if offset1aaa == b"\x03\x01\x00\x01":
                        offset2aaa = f.read(4)
                        if offset2aaa == b"\x01\x00\x00\x05":
                            f.seek(4,1)
                            triangleXScale = unpack("<f", f.read(4))[0]
                            triangleYScale = unpack("<f", f.read(4))[0]
                            triangleZScale = unpack("<f", f.read(4))[0]
                            triangleWScale = unpack("<f", f.read(4))[0]
                            sx = 65536/ triangleXScale if triangleXScale else 1
                            sy = 65536/ triangleYScale if triangleYScale else 1
                            sz = 65536/ triangleZScale if triangleZScale else 1
                            for i in range(minimum, maximum):
                                x, z, y = vertices3a[i]
                                
                                vertices3a[i] = (
                                    x * sx,
                                    z * sz,
                                    y * sy
                                    
                                )
                                        
                    weightoffset = data.find(b"\x05\xC0",f.tell())
                    
                    if weightoffset != -1:
                        f.seek(weightoffset+2)
                        
                        weightcount = unpack("B", f.read(1))[0]
                        weightflag = unpack("B", f.read(1))[0]
                        if weightflag == 0x6E:
                            for i in range(weightcount):
                                w1 = unpack("B", f.read(1))[0]
                                w2 = unpack("B", f.read(1))[0]
                                w3 = unpack("B", f.read(1))[0]
                                null = unpack("B", f.read(1))[0]*0

                                w1/=255
                                w2/=255
                                w3/=255
                                    
                                    
                                    
                                
                                    
                                weights3a.append([w1,w2,w3])

                                
                                     
                                
                    # 0x803F83C0 faces
                    offsetset = data.find(
                        b"\x80\x3F\x83\xC0",
                        f.tell()
                    )

                    if offsetset == -1:
                        continue

                    f.seek(offsetset + 4)

                    uu = f.read(1)[0]
                    un = f.read(1)[0]

                    indices = []
                    flags = []

                    for i in range(uu * 4):

                        value = f.read(1)[0]

                        if value > 127:
                            index = (value - 128) // 3
                            flag = 128
                        else:
                            index = value // 3
                            flag = 0

                        indices.append(index)
                        flags.append(flag)

                    # Original face combinations
                    hhhggg = maximum - 1

                    for i in range(len(indices) - 2):

                        a = indices[i] + minimum
                        b = indices[i + 1] + minimum
                        c = indices[i + 2] + minimum

                        if max(a, b, c) > hhhggg:
                            continue

                        if flags[i + 2] != 128:

                            faces3a.append((a, b, c))

                        
                        

            f.seek(0)
            Chunkssss1 = f.read()

            f.seek(0)
                            
                                                
                                            
                                            
                                            
                                        
                                    
    if TextureCount != 0:
        if MaterialCount == 0:
            pass
        elif MaterialCount == 1:
            collection = bpy.data.collections.new(os.path.basename(os.path.splitext(filepath)[0]))
            bpy.context.scene.collection.children.link(collection)

            mesh = bpy.data.meshes.new("0x030100010380XX6C_%s" % (os.path.basename(os.path.splitext(filepath)[0])))
            mesh.from_pydata(vertices, [], faces)
            objects = bpy.data.objects.new("0x030100010380XX6C_%s" % (os.path.basename(os.path.splitext(filepath)[0])), mesh)
            collection.objects.link(objects)

            

            objects.parent = arma
            armamodifier = objects.modifiers.new("GHG Armature Modifier", "ARMATURE")
            armamodifier.object = arma

            arma.show_in_front = True

            vtxgrps1 = {}
            for bone in arma.data.bones:
                vtxgrps1[bone.name] = objects.vertex_groups.new(name = bone.name)

            
                
            
                

            mesh3 = bpy.data.meshes.new("0x040200010380XX6C_%s" % (os.path.basename(os.path.splitext(filepath)[0])))
            mesh3.from_pydata(vertices3, [], faces3)
            objects3 = bpy.data.objects.new("0x040200010380XX6C_%s" % (os.path.basename(os.path.splitext(filepath)[0])), mesh3)
            collection.objects.link(objects3)

            objects3.parent = arma
            armamodifier3 = objects3.modifiers.new("GHG Armature Modifier", "ARMATURE")
            armamodifier3.object = arma

            arma.show_in_front = True

            vtxgrps = {}
            for bone in arma.data.bones:
                vtxgrps[bone.name] = objects3.vertex_groups.new(name = bone.name)
                
            

            idxuv1=0

            if idxuv1 == 0:

                uv_layer = mesh3.uv_layers.new(name="UVMap")

                for loop in mesh3.loops:
                    vi = loop.vertex_index

                    if vi < len(uvs3):
                        uv_layer.data[loop.index].uv = uvs3[vi]
                    else:
                        idxuv1+=1
                        if idxuv1 == 1:
                            uv_tex3 = mesh3.uv_layers.new()
                            uv_layer3 = mesh3.uv_layers[0].data
                            vert_loops3 = {}
                            for l in mesh3.loops:
                                vert_loops3.setdefault(l.vertex_index, []).append(l.index)
                            for i, coord in enumerate(uvs3):
                                for li in vert_loops3[i]:
                                    uv_layer3[li].uv = coord

            mesh3a = bpy.data.meshes.new("0x030200010380XX6D_%s" % (os.path.basename(os.path.splitext(filepath)[0])))
            mesh3a.from_pydata(vertices3a, [], faces3a)
            objects3a = bpy.data.objects.new("0x030200010380XX6D_%s" % (os.path.basename(os.path.splitext(filepath)[0])), mesh3a)
            collection.objects.link(objects3a)
            
            
            #for poly in mesh3a.polygons:
            #poly.use_smooth = True
            mesh3a.update()   
            """normz = [(v.normal) for v in mesh3a.vertices]
            for vert, nz in zip(mesh3a.vertices, vnz_z):
                normal = vert.normal.copy()
                
                if isinstance(nz, (list, tuple)):
                    if not nz:
                        continue
                    nz = nz[0]
                    
                    nz = max(-1.0, min(1.0, float(nz)))
                    
                    nx = normal.x
                    ny = normal.z
                    
                    
                    
                    length = math.sqrt(nx*nx+ny*ny)
                    scale = math.sqrt(1.0 - nz*nz)
                    
                    if length > 0.000001:
                        nx = (nx / length) * scale
                        ny = (ny / length) * scale
                        
                        n = mathutils.Vector((nx,nz,ny))
                        n.normalized()
                        
                        normz[vert.index] = tuple(n)
                
            
            
            if hasattr(mesh3a, "use_auto_smooth"):
                mesh3a.use_auto_smooth = True
                
            if normz:
                mesh3a.normals_split_custom_set_from_vertices(normz)
            mesh3a.update()"""

            idxuv1=0

            if idxuv1 == 0:

                uv_layer = mesh3a.uv_layers.new(name="UVMap")

                for loop in mesh3a.loops:
                    vi0 = loop.vertex_index

                    if vi0 < len(uvs3a):
                        uv_layer.data[loop.index].uv = uvs3a[vi0]
                    else:
                        idxuv1+=1
                        if idxuv1 == 1:
                            uv_tex3a = mesh3a.uv_layers.new()
                            uv_layer3a = mesh3a.uv_layers[0].data
                            vert_loops3a = {}
                            for l in mesh3a.loops:
                                vert_loops3a.setdefault(l.vertex_index, []).append(l.index)
                            for i, coord in enumerate(uvs3a):
                                for li in vert_loops3a[i]:
                                    uv_layer3a[li].uv = coord

            objects3a.parent = arma
            armamodifier3a = objects3a.modifiers.new("GHG Armature Modifier", "ARMATURE")
            armamodifier3a.object = arma

            arma.show_in_front = True
            
            vtxgrpsa = {}
            for bone in arma.data.bones:
                vtxgrpsa[bone.name] = objects3a.vertex_groups.new(name = bone.name)

            vtxgrpsa.add([vtx_ids], 1, "REPLACE")

            """for vtx_ids, bone_id in zip(vtx_id, bone_names):
                if vtx_id >= len(obj.data.vertices):
                    continue

                groups = obj.vertex_groups(bone_id)

                if group is None:
                    group = obj.vertex_groups.new(bone_id)

                groups.add([vtx_ids], 1, "REPLACE")"""

            """mesh_obj = bpy.data.objects[os.path.basename(os.path.splitext(filepath)[0])]
            armature_obj = bpy.data.objects["GHG Armature"]

            for group in list(mesh_obj.vertex_groups):
                mesh_obj.vertex_groups.remove(group)

            bpy.ops.object.select_all(action="DESELECT")

            mesh_obj.select_set(True)
            armature_obj.select_set(True)

            bpy.context.view_layer.objects.active = armature_obj

            bpy.ops.object.parent_set(type="ARMATURE_AUTO")"""

        elif MaterialCount != 0:
            collection = bpy.data.collections.new(os.path.basename(os.path.splitext(filepath)[0]))
            bpy.context.scene.collection.children.link(collection)

            mesh = bpy.data.meshes.new("0x030100010380XX6C_%s" % (os.path.basename(os.path.splitext(filepath)[0])))
            mesh.from_pydata(vertices, [], faces)
            objects = bpy.data.objects.new("0x030100010380XX6C_%s" % (os.path.basename(os.path.splitext(filepath)[0])), mesh)
            collection.objects.link(objects)

            

            objects.parent = arma
            armamodifier = objects.modifiers.new("GHG Armature Modifier", "ARMATURE")
            armamodifier.object = arma

            arma.show_in_front = True

            vtxgrps1 = {}
            for bone in arma.data.bones:
                vtxgrps1[bone.name] = objects.vertex_groups.new(name = bone.name)
                    

                

            
                
            
                

            mesh3 = bpy.data.meshes.new("0x040200010380XX6C_%s" % (os.path.basename(os.path.splitext(filepath)[0])))
            mesh3.from_pydata(vertices3, [], faces3)
            objects3 = bpy.data.objects.new("0x040200010380XX6C_%s" % (os.path.basename(os.path.splitext(filepath)[0])), mesh3)
            collection.objects.link(objects3)

            objects3.parent = arma
            armamodifier3 = objects3.modifiers.new("GHG Armature Modifier", "ARMATURE")
            armamodifier3.object = arma

            arma.show_in_front = True

            vtxgrps = {}
            for bone in arma.data.bones:
                vtxgrps[bone.name] = objects3.vertex_groups.new(name = bone.name)
                
            

            idxuv1=0

            if idxuv1 == 0:

                uv_layer = mesh3.uv_layers.new(name="UVMap")

                for loop in mesh3.loops:
                    vi = loop.vertex_index

                    if vi < len(uvs3):
                        uv_layer.data[loop.index].uv = uvs3[vi]
                    else:
                        idxuv1+=1
                        if idxuv1 == 1:
                            uv_tex3 = mesh3.uv_layers.new()
                            uv_layer3 = mesh3.uv_layers[0].data
                            vert_loops3 = {}
                            for l in mesh3.loops:
                                vert_loops3.setdefault(l.vertex_index, []).append(l.index)
                            for i, coord in enumerate(uvs3):
                                for li in vert_loops3[i]:
                                    uv_layer3[li].uv = coord

            mesh3a = bpy.data.meshes.new("0x030200010380XX6D_%s" % (os.path.basename(os.path.splitext(filepath)[0])))
            mesh3a.from_pydata(vertices3a, [], faces3a)
            objects3a = bpy.data.objects.new("0x030200010380XX6D_%s" % (os.path.basename(os.path.splitext(filepath)[0])), mesh3a)
            collection.objects.link(objects3a)
            
            
            #for poly in mesh3a.polygons:
            #poly.use_smooth = True
            mesh3a.update()   
            """normz = [(v.normal) for v in mesh3a.vertices]
            for vert, nz in zip(mesh3a.vertices, vnz_z):
                normal = vert.normal.copy()
                
                if isinstance(nz, (list, tuple)):
                    if not nz:
                        continue
                    nz = nz[0]
                    
                    nz = max(-1.0, min(1.0, float(nz)))
                    
                    nx = normal.x
                    ny = normal.z
                    
                    
                    
                    length = math.sqrt(nx*nx+ny*ny)
                    scale = math.sqrt(1.0 - nz*nz)
                    
                    if length > 0.000001:
                        nx = (nx / length) * scale
                        ny = (ny / length) * scale
                        
                        n = mathutils.Vector((nx,nz,ny))
                        n.normalized()
                        
                        normz[vert.index] = tuple(n)
                
            
            
            if hasattr(mesh3a, "use_auto_smooth"):
                mesh3a.use_auto_smooth = True
                
            if normz:
                mesh3a.normals_split_custom_set_from_vertices(normz)
            mesh3a.update()"""

            idxuv1=0

            if idxuv1 == 0:

                uv_layer = mesh3a.uv_layers.new(name="UVMap")

                for loop in mesh3a.loops:
                    vi0 = loop.vertex_index

                    if vi0 < len(uvs3a):
                        uv_layer.data[loop.index].uv = uvs3a[vi0]
                    else:
                        idxuv1+=1
                        if idxuv1 == 1:
                            uv_tex3a = mesh3a.uv_layers.new()
                            uv_layer3a = mesh3a.uv_layers[0].data
                            vert_loops3a = {}
                            for l in mesh3a.loops:
                                vert_loops3a.setdefault(l.vertex_index, []).append(l.index)
                            for i, coord in enumerate(uvs3a):
                                for li in vert_loops3a[i]:
                                    uv_layer3a[li].uv = coord

            objects3a.parent = arma
            armamodifier3a = objects3a.modifiers.new("GHG Armature Modifier", "ARMATURE")
            armamodifier3a.object = arma

            arma.show_in_front = True
            
            vtxgrpsa = {}
            bonenames=[]

            combined = {}
            for bone in arma.data.bones:
                bonenames.append(bone.name)

                group = objects3a.vertex_groups.get(bone.name)

                if group is None:
                    group = objects3a.vertex_groups.new(name=bone.name)

                vtxgrpsa[bone.name] = group

            """for vertex_id in range(min(len(weights3a), len(bonepallette), len(objects3a.data.vertices))):
                boneids = bonepallette[vertex_id]
                weights = weights3a[vertex_id]

                total = sum(weights)

                if total > 0:
                    for boneid, weight in zip(boneids, weights):
                        boneid = int(boneid)
                        weight = weight

                        skininfo.append((vertex_id, boneid, weight))"""

            """for vtx in objects3a.data.vertices:
                weights=[]
                for i, bone in enumerate(arma.data.bones[1:BoneCount], 1):
                    pos = ( objects3a.matrix_world.inverted()
                            @ arma.matrix_world
                            @ bone.head_local
                    )

                    distance = (vtx.co-pos).length

                    weights.append((bone.name, distance))

                weights.sort(key=lambda a: a[1])

                weights = weights[:3]
                weights = [(i, 1.0 / max(d, 0.000001)**2)
                for i, d in weights
                ]

                total = sum(w for i, w in weights)

                if total > 0:
                    for boneid, weight in weights:
                        skininfo.append((vtx.index, boneid, weight/total))
                


            for vertex_id, bonename, weight in skininfo:
                objects3a.vertex_groups[bonename].add([vertex_id], weight, "REPLACE")"""

            for vertex_id in range(min(len(weights3a), len(bonepallette))):
                for boneid, weight in zip(bonepallette[vertex_id], weights3a[vertex_id]):
                    skininfo.append((vertex_id, boneid, weight))

            for vertex_id, boneid, weight in skininfo:

                boneid = int(boneid)
                if 0 <= vertex_id < len(objects3a.data.vertices):
                    if 0 <= boneid < len(bonenames):

                        bonename = bonenames[int(boneid)]
                        objects3a.vertex_groups[bonename].add([vertex_id], weight, "REPLACE")
                        
                        print(vertex_id, bonename, weight)

            """for vtx in objects3a.data.vertices:
                weights = []
                for i in range(1, BoneCount):
                    bone = skel.bones[bone_indices[i]]

                    x = vtx.co.x - bone.head_local.x
                    y = vtx.co.y - bone.head_local.y
                    z = vtx.co.z - bone.head_local.z

                    distance = (x*x + y*y + z*z)**0.5

                    weights.append((i, distance))

                weights.sort(key=lambda a: a[1])
                weights = weights[:3]

                weights = [(i, 1.0 / max(d, 0.000001)**2)
                           for i, d in weights]

                total = sum(w for i, w in weights)

                for i, w in weights:
                    name = bone_indices[i]

                    group = objects3a.vertex_groups.get(name)

                    if group is None:
                        group = objects3a.vertex_groups.new(name=name)

                    group.add([vtx.index], w/ total, "REPLACE")"""

        
    elif TextureCount == 0:
        if MaterialCount == 0:
            pass
        elif MaterialCount == 1:
            collection = bpy.data.collections.new(os.path.basename(os.path.splitext(filepath)[0]))
            bpy.context.scene.collection.children.link(collection)

            mesh = bpy.data.meshes.new("0x030100010380XX6C_%s" % (os.path.basename(os.path.splitext(filepath)[0])))
            mesh.from_pydata(vertices, [], faces)
            objects = bpy.data.objects.new("0x030100010380XX6C_%s" % (os.path.basename(os.path.splitext(filepath)[0])), mesh)
            collection.objects.link(objects)

            

            objects.parent = arma
            armamodifier = objects.modifiers.new("GHG Armature Modifier", "ARMATURE")
            armamodifier.object = arma

            arma.show_in_front = True

            vtxgrps1 = {}
            for bone in arma.data.bones:
                vtxgrps1[bone.name] = objects.vertex_groups.new(name = bone.name)
                    

                

            
                
            
                

            mesh3 = bpy.data.meshes.new("0x040200010380XX6C_%s" % (os.path.basename(os.path.splitext(filepath)[0])))
            mesh3.from_pydata(vertices3, [], faces3)
            objects3 = bpy.data.objects.new("0x040200010380XX6C_%s" % (os.path.basename(os.path.splitext(filepath)[0])), mesh3)
            collection.objects.link(objects3)

            objects3.parent = arma
            armamodifier3 = objects3.modifiers.new("GHG Armature Modifier", "ARMATURE")
            armamodifier3.object = arma

            arma.show_in_front = True

            vtxgrps = {}
            for bone in arma.data.bones:
                vtxgrps[bone.name] = objects3.vertex_groups.new(name = bone.name)
                
            

            idxuv1=0

            if idxuv1 == 0:

                uv_layer = mesh3.uv_layers.new(name="UVMap")

                for loop in mesh3.loops:
                    vi = loop.vertex_index

                    if vi < len(uvs3):
                        uv_layer.data[loop.index].uv = uvs3[vi]
                    else:
                        idxuv1+=1
                        if idxuv1 == 1:
                            uv_tex3 = mesh3.uv_layers.new()
                            uv_layer3 = mesh3.uv_layers[0].data
                            vert_loops3 = {}
                            for l in mesh3.loops:
                                vert_loops3.setdefault(l.vertex_index, []).append(l.index)
                            for i, coord in enumerate(uvs3):
                                for li in vert_loops3[i]:
                                    uv_layer3[li].uv = coord

            mesh3a = bpy.data.meshes.new("0x030200010380XX6D_%s" % (os.path.basename(os.path.splitext(filepath)[0])))
            mesh3a.from_pydata(vertices3a, [], faces3a)
            objects3a = bpy.data.objects.new("0x030200010380XX6D_%s" % (os.path.basename(os.path.splitext(filepath)[0])), mesh3a)
            collection.objects.link(objects3a)

            mesh3b = bpy.data.meshes.new("0x030200010380XX6D_%s" % (os.path.basename(os.path.splitext(filepath)[0])))
            mesh3b.from_pydata(vverts, [], ffaces)
            objects3b = bpy.data.objects.new("0x030200010380XX6D_%s" % (os.path.basename(os.path.splitext(filepath)[0])), mesh3b)
            collection.objects.link(objects3b)
            
            
            #for poly in mesh3a.polygons:
            #poly.use_smooth = True   
            """normz = [(v.normal) for v in mesh3a.vertices]
            for vert, nz in zip(mesh3a.vertices, vnz_z):
                normal = vert.normal.copy()
                
                if isinstance(nz, (list, tuple)):
                    if not nz:
                        continue
                    nz = nz[0]
                    
                    nz = max(-1.0, min(1.0, float(nz)))
                    
                    nx = normal.x
                    ny = normal.z
                    
                    
                    
                    length = math.sqrt(nx*nx+ny*ny)
                    scale = math.sqrt(1.0 - nz*nz)
                    
                    if length > 0.000001:
                        nx = (nx / length) * scale
                        ny = (ny / length) * scale
                        
                        n = mathutils.Vector((nx,nz,ny))
                        n.normalized()
                        
                        normz[vert.index] = tuple(n)
                
            
            
            if hasattr(mesh3a, "use_auto_smooth"):
                mesh3a.use_auto_smooth = True
                
            if normz:
                mesh3a.normals_split_custom_set_from_vertices(normz)
            mesh3a.update()"""

            idxuv1=0

            if idxuv1 == 0:

                uv_layer = mesh3a.uv_layers.new(name="UVMap")

                for loop in mesh3a.loops:
                    vi0 = loop.vertex_index

                    if vi0 < len(uvs3a):
                        uv_layer.data[loop.index].uv = uvs3a[vi0]
                    else:
                        idxuv1+=1
                        if idxuv1 == 1:
                            uv_tex3a = mesh3a.uv_layers.new()
                            uv_layer3a = mesh3a.uv_layers[0].data
                            vert_loops3a = {}
                            for l in mesh3a.loops:
                                vert_loops3a.setdefault(l.vertex_index, []).append(l.index)
                            for i, coord in enumerate(uvs3a):
                                for li in vert_loops3a[i]:
                                    uv_layer3a[li].uv = coord

            objects3a.parent = arma
            armamodifier3a = objects3a.modifiers.new("GHG Armature Modifier", "ARMATURE")
            armamodifier3a.object = arma

            arma.show_in_front = True
            
            vtxgrpsa = {}
            bonenames=[]

            combined = {}
            for bone in arma.data.bones:
                bonenames.append(bone.name)

                group = objects3a.vertex_groups.get(bone.name)

                if group is None:
                    group = objects3a.vertex_groups.new(name=bone.name)

                vtxgrpsa[bone.name] = group

            """for vertex_id in range(min(len(weights3a), len(bonepallette), len(objects3a.data.vertices))):
                boneids = bonepallette[vertex_id]
                weights = weights3a[vertex_id]

                total = sum(weights)

                if total > 0:
                    for boneid, weight in zip(boneids, weights):
                        boneid = int(boneid)
                        weight = weight

                        skininfo.append((vertex_id, boneid, weight))"""

            """for vtx in objects3a.data.vertices:
                weights=[]
                for i, bone in enumerate(arma.data.bones[1:BoneCount], 1):
                    pos = ( objects3a.matrix_world.inverted()
                            @ arma.matrix_world
                            @ bone.head_local
                    )

                    distance = (vtx.co-pos).length

                    weights.append((bone.name, distance))

                weights.sort(key=lambda a: a[1])

                weights = weights[:3]
                weights = [(i, 1.0 / max(d, 0.000001)**2)
                for i, d in weights
                ]

                total = sum(w for i, w in weights)

                if total > 0:
                    for boneid, weight in weights:
                        skininfo.append((vtx.index, boneid, weight/total))
                


            for vertex_id, bonename, weight in skininfo:
                objects3a.vertex_groups[bonename].add([vertex_id], weight, "REPLACE")"""

            for vertex_id in range(min(len(weights3a), len(bonepallette))):
                for boneid, weight in zip(bonepallette[vertex_id], weights3a[vertex_id]):
                    skininfo.append((vertex_id, boneid, weight))

            for vertex_id, boneid, weight in skininfo:

                boneid = int(boneid)
                if 0 <= vertex_id < len(objects3a.data.vertices):
                    if 0 <= boneid < len(bonenames):

                        bonename = bonenames[int(boneid)]
                        objects3a.vertex_groups[bonename].add([vertex_id], weight, "REPLACE")
                        
                        print(vertex_id, bonename, weight)

            """for vtx in objects3a.data.vertices:
                weights = []
                for i in range(1, BoneCount):
                    bone = skel.bones[bone_indices[i]]

                    x = vtx.co.x - bone.head_local.x
                    y = vtx.co.y - bone.head_local.y
                    z = vtx.co.z - bone.head_local.z

                    distance = (x*x + y*y + z*z)**0.5

                    weights.append((i, distance))

                weights.sort(key=lambda a: a[1])
                weights = weights[:3]

                weights = [(i, 1.0 / max(d, 0.000001)**2)
                           for i, d in weights]

                total = sum(w for i, w in weights)

                for i, w in weights:
                    name = bone_indices[i]

                    group = objects3a.vertex_groups.get(name)

                    if group is None:
                        group = objects3a.vertex_groups.new(name=name)

                    group.add([vtx.index], w/ total, "REPLACE")"""

        elif MaterialCount != 0:
            collection = bpy.data.collections.new(os.path.basename(os.path.splitext(filepath)[0]))
            bpy.context.scene.collection.children.link(collection)

            mesh = bpy.data.meshes.new("0x030100010380XX6C_%s" % (os.path.basename(os.path.splitext(filepath)[0])))
            mesh.from_pydata(vertices, [], faces)
            objects = bpy.data.objects.new("0x030100010380XX6C_%s" % (os.path.basename(os.path.splitext(filepath)[0])), mesh)
            collection.objects.link(objects)

            

            objects.parent = arma
            armamodifier = objects.modifiers.new("GHG Armature Modifier", "ARMATURE")
            armamodifier.object = arma

            arma.show_in_front = True

            vtxgrps1 = {}
            for bone in arma.data.bones:
                vtxgrps1[bone.name] = objects.vertex_groups.new(name = bone.name)
                    

                

            
                
            
                

            mesh3 = bpy.data.meshes.new("0x040200010380XX6C_%s" % (os.path.basename(os.path.splitext(filepath)[0])))
            mesh3.from_pydata(vertices3, [], faces3)
            objects3 = bpy.data.objects.new("0x040200010380XX6C_%s" % (os.path.basename(os.path.splitext(filepath)[0])), mesh3)
            collection.objects.link(objects3)

            objects3.parent = arma
            armamodifier3 = objects3.modifiers.new("GHG Armature Modifier", "ARMATURE")
            armamodifier3.object = arma

            arma.show_in_front = True

            vtxgrps = {}
            for bone in arma.data.bones:
                vtxgrps[bone.name] = objects3.vertex_groups.new(name = bone.name)
                
            

            idxuv1=0

            if idxuv1 == 0:

                uv_layer = mesh3.uv_layers.new(name="UVMap")

                for loop in mesh3.loops:
                    vi = loop.vertex_index

                    if vi < len(uvs3):
                        uv_layer.data[loop.index].uv = uvs3[vi]
                    else:
                        idxuv1+=1
                        if idxuv1 == 1:
                            uv_tex3 = mesh3.uv_layers.new()
                            uv_layer3 = mesh3.uv_layers[0].data
                            vert_loops3 = {}
                            for l in mesh3.loops:
                                vert_loops3.setdefault(l.vertex_index, []).append(l.index)
                            for i, coord in enumerate(uvs3):
                                for li in vert_loops3[i]:
                                    uv_layer3[li].uv = coord

            mesh3a = bpy.data.meshes.new("0x030200010380XX6D_%s" % (os.path.basename(os.path.splitext(filepath)[0])))
            mesh3a.from_pydata(vertices3a, [], faces3a)
            objects3a = bpy.data.objects.new("0x030200010380XX6D_%s" % (os.path.basename(os.path.splitext(filepath)[0])), mesh3a)
            collection.objects.link(objects3a)
            
            
            #for poly in mesh3a.polygons:
            #poly.use_smooth = True
            mesh3a.update()   
            """normz = [(v.normal) for v in mesh3a.vertices]
            for vert, nz in zip(mesh3a.vertices, vnz_z):
                normal = vert.normal.copy()
                
                if isinstance(nz, (list, tuple)):
                    if not nz:
                        continue
                    nz = nz[0]
                    
                    nz = max(-1.0, min(1.0, float(nz)))
                    
                    nx = normal.x
                    ny = normal.z
                    
                    
                    
                    length = math.sqrt(nx*nx+ny*ny)
                    scale = math.sqrt(1.0 - nz*nz)
                    
                    if length > 0.000001:
                        nx = (nx / length) * scale
                        ny = (ny / length) * scale
                        
                        n = mathutils.Vector((nx,nz,ny))
                        n.normalized()
                        
                        normz[vert.index] = tuple(n)
                
            
            
            if hasattr(mesh3a, "use_auto_smooth"):
                mesh3a.use_auto_smooth = True
                
            if normz:
                mesh3a.normals_split_custom_set_from_vertices(normz)
            mesh3a.update()"""

            idxuv1=0

            if idxuv1 == 0:

                uv_layer = mesh3a.uv_layers.new(name="UVMap")

                for loop in mesh3a.loops:
                    vi0 = loop.vertex_index

                    if vi0 < len(uvs3a):
                        uv_layer.data[loop.index].uv = uvs3a[vi0]
                    else:
                        idxuv1+=1
                        if idxuv1 == 1:
                            uv_tex3a = mesh3a.uv_layers.new()
                            uv_layer3a = mesh3a.uv_layers[0].data
                            vert_loops3a = {}
                            for l in mesh3a.loops:
                                vert_loops3a.setdefault(l.vertex_index, []).append(l.index)
                            for i, coord in enumerate(uvs3a):
                                for li in vert_loops3a[i]:
                                    uv_layer3a[li].uv = coord

            objects3a.parent = arma
            armamodifier3a = objects3a.modifiers.new("GHG Armature Modifier", "ARMATURE")
            armamodifier3a.object = arma

            arma.show_in_front = True
            
            vtxgrpsa = {}
            bonenames=[]

            combined = {}
            for bone in arma.data.bones:
                bonenames.append(bone.name)

                group = objects3a.vertex_groups.get(bone.name)

                if group is None:
                    group = objects3a.vertex_groups.new(name=bone.name)

                vtxgrpsa[bone.name] = group

            """for vertex_id in range(min(len(weights3a), len(bonepallette), len(objects3a.data.vertices))):
                boneids = bonepallette[vertex_id]
                weights = weights3a[vertex_id]

                total = sum(weights)

                if total > 0:
                    for boneid, weight in zip(boneids, weights):
                        boneid = int(boneid)
                        weight = weight

                        skininfo.append((vertex_id, boneid, weight))"""

            """for vtx in objects3a.data.vertices:
                weights=[]
                for i, bone in enumerate(arma.data.bones[1:BoneCount], 1):
                    pos = ( objects3a.matrix_world.inverted()
                            @ arma.matrix_world
                            @ bone.head_local
                    )

                    distance = (vtx.co-pos).length

                    weights.append((bone.name, distance))

                weights.sort(key=lambda a: a[1])

                weights = weights[:3]
                weights = [(i, 1.0 / max(d, 0.000001)**2)
                for i, d in weights
                ]

                total = sum(w for i, w in weights)

                if total > 0:
                    for boneid, weight in weights:
                        skininfo.append((vtx.index, boneid, weight/total))
                


            for vertex_id, bonename, weight in skininfo:
                objects3a.vertex_groups[bonename].add([vertex_id], weight, "REPLACE")"""

            for vertex_id in range(min(len(weights3a), len(bonepallette))):
                for boneid, weight in zip(bonepallette[vertex_id], weights3a[vertex_id]):
                    skininfo.append((vertex_id, boneid, weight))

            for vertex_id, boneid, weight in skininfo:

                boneid = int(boneid)
                if 0 <= vertex_id < len(objects3a.data.vertices):
                    if 0 <= boneid < len(bonenames):

                        bonename = bonenames[int(boneid)]
                        objects3a.vertex_groups[bonename].add([vertex_id], weight, "REPLACE")
                        
                        print(vertex_id, bonename, weight)

            """for vtx in objects3a.data.vertices:
                weights = []
                for i in range(1, BoneCount):
                    bone = skel.bones[bone_indices[i]]

                    x = vtx.co.x - bone.head_local.x
                    y = vtx.co.y - bone.head_local.y
                    z = vtx.co.z - bone.head_local.z

                    distance = (x*x + y*y + z*z)**0.5

                    weights.append((i, distance))

                weights.sort(key=lambda a: a[1])
                weights = weights[:3]

                weights = [(i, 1.0 / max(d, 0.000001)**2)
                           for i, d in weights]

                total = sum(w for i, w in weights)

                for i, w in weights:
                    name = bone_indices[i]

                    group = objects3a.vertex_groups.get(name)

                    if group is None:
                        group = objects3a.vertex_groups.new(name=name)

                    group.add([vtx.index], w/ total, "REPLACE")"""

    if TextureCount == 0:
        if MaterialCount == 0:
            pass
        elif MaterialCount == 1:
            if bpy.ops.object.mode_set.poll():
                bpy.ops.object.mode_set(mode='OBJECT')

            for obj in bpy.data.objects:
                obj.select_set(obj.type == 'MESH')

            bpy.context.view_layer.objects.active = bpy.context.selected_objects[0]
            
            bpy.ops.object.join()

            try:
                material = bpy.data.materials['Material']
                material1 = bpy.data.materials['Dots Stroke']
                bpy.data.materials.remove(material)
                bpy.data.materials.remove(material1)
            except:
                KeyError

            mat1 = bpy.data.materials.new(name="default")
            mat2 = bpy.data.materials.new(name="ghg materials")

            bpy.context.selected_objects[0].data.materials.append(mat1)
            bpy.context.selected_objects[0].data.materials.append(mat2)
            mat2.use_nodes = True

            bpy.context.object.active_material_index = 1



            nodes2 = mat2.node_tree.nodes
            links2 = mat2.node_tree.links

            mat2.node_tree.nodes.clear()

            bsdf_node = nodes2.new(type="ShaderNodeBsdfPrincipled")

            output_mat_node = nodes2.new(type="ShaderNodeOutputMaterial")

            bpy.data.materials["ghg materials"].node_tree.nodes["Principled BSDF"].inputs[2].default_value = 1
            bpy.data.materials["ghg materials"].node_tree.nodes["Principled BSDF"].inputs[12].default_value = 0
            links2.new(bsdf_node.outputs["BSDF"], output_mat_node.inputs["Surface"])

            mat2.blend_method="HASHED"

            matiidx1=0

            if bpy.context.active_object is not None:
                obj = bpy.context.active_object
                if obj.data and hasattr(obj.data, "ghg materials"):
                    if mat2.name not in obj.data.materials:
                        obj.data.materials.append(mat2)
                    else:
                        obj.data.materials[0] = mat2

            try:
                material = bpy.data.materials['default.001']
                material1 = bpy.data.materials['ghg materials.001']
                bpy.data.materials.remove(material)
                bpy.data.materials.remove(material1)
                bpy.ops.object.material_slot_remove_unused()
            except:
                KeyError
                
            bpy.ops.object.editmode_toggle()
            bpy.ops.object.material_slot_assign()
            bpy.ops.object.editmode_toggle()
            
            bpy.context.scene.name = os.path.basename(os.path.splitext(filepath)[0])
            bpy.ops.object.select_all(action='SELECT')
            bpy.ops.object.join()
            bpy.ops.object.shade_smooth()
            bpy.ops.object.editmode_toggle()
            bpy.ops.mesh.remove_doubles()
            bpy.ops.mesh.normals_make_consistent(inside=False)
            bpy.ops.object.editmode_toggle()

        elif MaterialCount != 0:
            obj_a2 = bpy.data.objects[os.path.basename(os.path.splitext(filepath)[0])]
            bpy.context.view_layer.objects.active = obj_a2
            bpy.ops.object.select_all(action='SELECT')
            mat1 = bpy.data.materials.new(name="ghg default")
            obj_a2.data.materials.append(mat1)
            mat1.use_nodes = True
            bpy.context.object.active_material_index = 0
            bpy.data.materials["ghg default"].node_tree.nodes["Principled BSDF"].inputs[2].default_value = 1
            bpy.data.materials["ghg default"].node_tree.nodes["Principled BSDF"].inputs[12].default_value = 0
            bpy.data.materials["ghg default"].node_tree.nodes["Principled BSDF"].inputs[0].default_value = (diffusesR[0], diffusesG[0], diffusesB[0], diffusesA[0])
            mat1.blend_method = 'HASHED'

    elif TextureCount != 0:
        if MaterialCount == 0:
            pass
        elif MaterialCount == 1:
            if bpy.ops.object.mode_set.poll():
                bpy.ops.object.mode_set(mode='OBJECT')

            for obj in bpy.data.objects:
                obj.select_set(obj.type == 'MESH')

            bpy.context.view_layer.objects.active = bpy.context.selected_objects[0]
            
            bpy.ops.object.join()

            try:
                material = bpy.data.materials['Material']
                material1 = bpy.data.materials['Dots Stroke']
                bpy.data.materials.remove(material)
                bpy.data.materials.remove(material1)
            except:
                KeyError

            mat1 = bpy.data.materials.new(name="default")
            mat2 = bpy.data.materials.new(name="ghg materials")

            bpy.context.selected_objects[0].data.materials.append(mat1)
            bpy.context.selected_objects[0].data.materials.append(mat2)
            mat2.use_nodes = True

            bpy.context.object.active_material_index = 1



            nodes2 = mat2.node_tree.nodes
            links2 = mat2.node_tree.links

            mat2.node_tree.nodes.clear()

            bsdf_node = nodes2.new(type="ShaderNodeBsdfPrincipled")

            mix_node = nodes2.new(type='ShaderNodeMix')

            vcol_node = nodes2.new(type='ShaderNodeVertexColor')

            output_mat_node = nodes2.new(type="ShaderNodeOutputMaterial")

            img_node = nodes2.new(type="ShaderNodeTexImage")
            mapping_node = nodes2.new(type="ShaderNodeMapping")
            coord_node = nodes2.new(type="ShaderNodeTexCoord")

            bpy.data.materials["ghg materials"].node_tree.nodes["Principled BSDF"].inputs[2].default_value = 1
            bpy.data.materials["ghg materials"].node_tree.nodes["Principled BSDF"].inputs[12].default_value = 0
            bpy.data.materials["ghg materials"].node_tree.nodes["Mix"].data_type = "RGBA"
            bpy.data.materials["ghg materials"].node_tree.nodes["Mix"].blend_type = "MULTIPLY"
            bpy.data.materials["ghg materials"].node_tree.nodes["Mix"].inputs[0].default_value = 1
            bpy.data.materials["ghg materials"].node_tree.nodes["Mix"].clamp_factor = True
            bpy.data.materials["ghg materials"].node_tree.nodes["Color Attribute"].layer_name = "GHG_VC_strip"

            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].vector_type = 'TEXTURE'
            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].inputs[1].default_value[0] = 0
            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].inputs[1].default_value[1] = 0
            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].inputs[1].default_value[2] = 0
            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].inputs[2].default_value[0] = 0
            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].inputs[2].default_value[1] = 0
            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].inputs[2].default_value[2] = 0
            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].inputs[3].default_value[0] = 1
            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].inputs[3].default_value[1] = 1
            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].inputs[3].default_value[2] = 1



            links2.new(coord_node.outputs["UV"],mapping_node.inputs["Vector"])
            links2.new(mapping_node.outputs["Vector"],img_node.inputs["Vector"])
            links2.new(mix_node.outputs["Result"],bsdf_node.inputs["Base Color"])
            links2.new(bsdf_node.outputs["BSDF"], output_mat_node.inputs["Surface"])
            links2.new(vcol_node.outputs["Color"], mix_node.inputs["A"])
            links2.new(img_node.outputs["Color"], mix_node.inputs["B"])
            links2.new(vcol_node.outputs["Alpha"], bsdf_node.inputs["Alpha"])

            img_node.image = bpy.data.images[0]

            mat2.blend_method="HASHED"

            matiidx1=0

            if bpy.context.active_object is not None:
                obj = bpy.context.active_object
                if obj.data and hasattr(obj.data, "ghg materials"):
                    if mat2.name not in obj.data.materials:
                        obj.data.materials.append(mat2)
                    else:
                        obj.data.materials[0] = mat2

            try:
                material = bpy.data.materials['default.001']
                material1 = bpy.data.materials['ghg materials.001']
                bpy.data.materials.remove(material)
                bpy.data.materials.remove(material1)
                bpy.ops.object.material_slot_remove_unused()
            except:
                KeyError
                
            bpy.ops.object.editmode_toggle()
            bpy.ops.object.material_slot_assign()
            bpy.ops.object.editmode_toggle()
            
            bpy.context.scene.name = os.path.basename(os.path.splitext(filepath)[0])
            bpy.ops.object.select_all(action='SELECT')
            bpy.ops.object.join()
            bpy.ops.object.shade_smooth()
            bpy.ops.object.editmode_toggle()
            bpy.ops.mesh.remove_doubles()
            bpy.ops.mesh.normals_make_consistent(inside=False)
            bpy.ops.object.editmode_toggle()

        elif MaterialCount != 0:
            """if bpy.ops.object.mode_set.poll():
                bpy.ops.object.mode_set(mode='OBJECT')

            for obj in bpy.data.objects:
                obj.select_set(obj.type == 'MESH')

            bpy.context.view_layer.objects.active = bpy.context.selected_objects[0]
            
            bpy.ops.object.join()

            try:
                material = bpy.data.materials['Material']
                material1 = bpy.data.materials['Dots Stroke']
                bpy.data.materials.remove(material)
                bpy.data.materials.remove(material1)
            except:
                KeyError

            mat1 = bpy.data.materials.new(name="default")
            mat2 = bpy.data.materials.new(name="ghg materials")

            bpy.context.selected_objects[0].data.materials.append(mat1)
            bpy.context.selected_objects[0].data.materials.append(mat2)
            mat2.use_nodes = True

            bpy.context.object.active_material_index = 1



            nodes2 = mat2.node_tree.nodes
            links2 = mat2.node_tree.links

            mat2.node_tree.nodes.clear()

            bsdf_node = nodes2.new(type="ShaderNodeBsdfPrincipled")

            mix_node = nodes2.new(type='ShaderNodeMix')

            vcol_node = nodes2.new(type='ShaderNodeVertexColor')

            output_mat_node = nodes2.new(type="ShaderNodeOutputMaterial")

            img_node = nodes2.new(type="ShaderNodeTexImage")
            mapping_node = nodes2.new(type="ShaderNodeMapping")
            coord_node = nodes2.new(type="ShaderNodeTexCoord")

            bpy.data.materials["ghg materials"].node_tree.nodes["Principled BSDF"].inputs[2].default_value = 1
            bpy.data.materials["ghg materials"].node_tree.nodes["Principled BSDF"].inputs[12].default_value = 0
            bpy.data.materials["ghg materials"].node_tree.nodes["Mix"].data_type = "RGBA"
            bpy.data.materials["ghg materials"].node_tree.nodes["Mix"].blend_type = "MULTIPLY"
            bpy.data.materials["ghg materials"].node_tree.nodes["Mix"].inputs[0].default_value = 1
            bpy.data.materials["ghg materials"].node_tree.nodes["Mix"].clamp_factor = True
            bpy.data.materials["ghg materials"].node_tree.nodes["Color Attribute"].layer_name = "GHG_VC_strip"

            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].vector_type = 'TEXTURE'
            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].inputs[1].default_value[0] = 0
            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].inputs[1].default_value[1] = 0
            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].inputs[1].default_value[2] = 0
            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].inputs[2].default_value[0] = 0
            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].inputs[2].default_value[1] = 0
            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].inputs[2].default_value[2] = 0
            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].inputs[3].default_value[0] = 1
            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].inputs[3].default_value[1] = 1
            bpy.data.materials["ghg materials"].node_tree.nodes["Mapping"].inputs[3].default_value[2] = 1



            links2.new(coord_node.outputs["UV"],mapping_node.inputs["Vector"])
            links2.new(mapping_node.outputs["Vector"],img_node.inputs["Vector"])
            links2.new(mix_node.outputs["Result"],bsdf_node.inputs["Base Color"])
            links2.new(bsdf_node.outputs["BSDF"], output_mat_node.inputs["Surface"])
            links2.new(vcol_node.outputs["Color"], mix_node.inputs["A"])
            links2.new(img_node.outputs["Color"], mix_node.inputs["B"])
            links2.new(vcol_node.outputs["Alpha"], bsdf_node.inputs["Alpha"])

            img_node.image = bpy.data.images[0]

            mat2.blend_method="HASHED"

            matiidx1=0

            if bpy.context.active_object is not None:
                obj = bpy.context.active_object
                if obj.data and hasattr(obj.data, "ghg materials"):
                    if mat2.name not in obj.data.materials:
                        obj.data.materials.append(mat2)
                    else:
                        obj.data.materials[0] = mat2

            try:
                material = bpy.data.materials['default.001']
                material1 = bpy.data.materials['ghg materials.001']
                bpy.data.materials.remove(material)
                bpy.data.materials.remove(material1)
                bpy.ops.object.material_slot_remove_unused()
            except:
                KeyError
                
            bpy.ops.object.editmode_toggle()
            bpy.ops.object.material_slot_assign()
            bpy.ops.object.editmode_toggle()
            
            bpy.context.scene.name = os.path.basename(os.path.splitext(filepath)[0])
            bpy.ops.object.select_all(action='SELECT')
            bpy.ops.object.join()
            bpy.ops.object.shade_smooth()
            bpy.ops.object.editmode_toggle()
            bpy.ops.mesh.remove_doubles()
            bpy.ops.mesh.normals_make_consistent(inside=False)
            bpy.ops.object.editmode_toggle()"""
            pass
