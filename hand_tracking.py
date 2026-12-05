
import cv2 
import mediapipe as mp 
import math

class HandTracking:
  def __init__(self) :
    self.mp_hand=mp.solutions.hands
    self.hands=self.mp_hand.Hands(
      max_num_hands=1,
      min_detection_confidence=0.5,
      min_tracking_confidence=0.5,
    )
    self.mp_draw=mp.solutions.drawing_utils
    self.hand_style=self.mp_draw.DrawingSpec(
      color=(255,132,31)
    )
    self.conection_style=self.mp_draw.DrawingSpec(
      color=(230,216,173),
      thickness=1
    )
    self.cap=cv2.VideoCapture(0)

  def get_hand_position(self):
    ret,frame=self.cap.read()
    if not ret: 
      return None , None
    frame=cv2.flip(frame,1)
    frame_rgb=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    results=self.hands.process(frame_rgb)
    if results.multi_hand_landmarks:
      for landmark in results.multi_hand_landmarks:
                    
          index = landmark.landmark[8]
          middle=landmark.landmark[9]
          thumb=landmark.landmark[4]
          wrist = landmark.landmark[0]
          pinch_distance = math.hypot(
              index.x - thumb.x,
              index.y - thumb.y)
          hand_angle = math.atan2(
              middle.y - wrist.y,
              middle.x - wrist.x)
          self.mp_draw.draw_landmarks(
                  frame,
                  landmark,
                  self.mp_hand.HAND_CONNECTIONS,
                  self.hand_style,
                  self.conection_style)
                    
      return(index.x,index.y,index.z,pinch_distance,hand_angle),frame
 
    return None , frame
  def release(self):
        self.cap.release()
        self.hands.close()
        cv2.destroyAllWindows()