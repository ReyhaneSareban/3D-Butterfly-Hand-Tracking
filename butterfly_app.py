import math
import cv2
from direct.showbase.ShowBase import ShowBase
from direct.actor.Actor import Actor
from panda3d.core import Texture,CardMaker

class ButterflyApp(ShowBase):

    def __init__(self):
        super().__init__()

        self.camera.setPos(0, -30, 0)
        self.camera.lookAt(0, 0, 0)
        
        self.background_texture = Texture()
        self.background_texture.setup2dTexture(
            640,
            480,
            Texture.T_unsigned_byte,
            Texture.F_rgb
        )

        cm = CardMaker("camera_background")
        aspect = self.getAspectRatio()
        cm.setFrame(
            -aspect,
            aspect,
            -1,
            1
        )

        self.background = self.render.attachNewNode(cm.generate())
        self.background.setPos(0, 5, 0)
        self.background.setScale(10)
        self.background.setDepthWrite(False)
        self.background.setDepthTest(False)
        self.background.setTexture(self.background_texture)

        self.butterfly = Actor("Butterfly_3D.glb")
        self.butterfly.reparentTo(self.render)
        self.base_scale = 3.0
        self.butterfly.setScale(self.base_scale)
        self.butterfly.setPos(0, 0, 0)

        animations = self.butterfly.getAnimNames()
        print("Available animations:", animations)
        if animations:
            self.butterfly.loop(animations[0])
        else:
            print("No skeletal animation found!")
        self.hand_angle_offset = None

        self.disableMouse()
        self.dragging = False
        self.last_mouse = None
        self.accept("mouse1", self.start_drag)
        self.accept("mouse1-up", self.stop_drag)
        self.taskMgr.add(
            self.rotate_model,
            "rotate_model"
        )

    def update_background(self, frame):
        if frame is None:
            return
        frame = cv2.flip(frame, 0)
        self.background_texture.setRamImage(
            frame.tobytes()
        )

    def move_butterfly(self, x, y, z, pinch, angle):
        target_x = (x - 0.5) * 8
        target_z = (0.5 - y) * 5
        target_y = max(-3, min(2, z * 8))
        current = self.butterfly.getPos()
        new_x = current.x + (target_x - current.x) * 0.12
        new_y = current.y + (target_y - current.y) * 0.12
        new_z = current.z + (target_z - current.z) * 0.12
        self.butterfly.setPos(new_x,new_y,new_z)

        if self.hand_angle_offset is None:
            self.hand_angle_offset = angle
        angle_difference = (angle - self.hand_angle_offset + math.pi) % (2 * math.pi) - math.pi
        target_r = math.degrees(angle_difference)
        current_r = self.butterfly.getR()
        new_r = current_r + (target_r - current_r) * 0.12
        self.butterfly.setR(new_r)

        target_scale = max(
            0.25,
            min(1.2, pinch * 3))
        current_scale = (self.butterfly.getScale().x /self.base_scale)
        new_scale = current_scale + (target_scale - current_scale) * 0.12
        self.butterfly.setScale(self.base_scale * new_scale)

    def start_drag(self):
        self.dragging = True
        self.last_mouse = None
    def stop_drag(self):
        self.dragging = False
    def rotate_model(self, task):
        if self.dragging and self.mouseWatcherNode.hasMouse():
            mouse = self.mouseWatcherNode.getMouse()
            x = mouse.getX()
            y = mouse.getY()
            if self.last_mouse is not None:
                dx = x - self.last_mouse[0]
                dy = y - self.last_mouse[1]
                self.butterfly.setH(self.butterfly.getH() - dx * 150)
                self.butterfly.setP(self.butterfly.getP() + dy * 150)
            self.last_mouse = (x, y)
        return task.cont





