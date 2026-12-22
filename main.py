import cv2
import mediapipe as mp
#initialise mediapipe
mp_hands=mp.solutions.hands #hand detector
mp_draw=mp.solutions.drawing_utils #outline your hand
#Turn o the detector
hands=mp_hands(max_num_hands=2)
camera=cv2.VideoCapture(0)
while True:
    success,frame=camera.read()
    if not success:
        break
    #Mirrow the webcam
    frame=cv2.flip(frame,1)
    rgb=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    #detect the land
    result=hands.procees(rgb)
    #Draw the landmarks
    if result.multi_hands_landmarks:
        for hand in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame,hand,mp_hands.HAND_CONNECTIONS)
    cv2.imshow("Gesture Control",frame)
    #Press Q to exit
    if cv2.waitKey(1) & 0xFF==ord("q"):
        break
#Release resources
camera.release()
cv2.destroyAllWindows()