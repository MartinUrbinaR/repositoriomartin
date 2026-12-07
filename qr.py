#error a partir del centro

import cv2
import numpy as np
import time
import math



#formula error
...
#Error = meta-donde estoy
...

mx=320
my=240
error_x=0
error_y=0
error_x_ant=0
error_y_ant=0
kp=2
kd=1
ki=0.5
anterior=time.time()
anterior=0
integral_x=0
integral_y=0

# Initialize detectors
qr_detector = cv2.QRCodeDetector()

aruco_dict = cv2.aruco.getPredefinedDictionary(
    cv2.aruco.DICT_4X4_50
)
aruco_detector = cv2.aruco.ArucoDetector(aruco_dict)

# Open webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:

        break

    bt=serial.Serial(PORT,115200,timeout=0.1,, write_timeout=0.1)

    if bt is not None:
        bt.close()

    # --- QR Code Detection ---
    data, points, _ = qr_detector.detectAndDecode(frame)

    if points is not None:
        pts = points.reshape(4, 2)
        cx, cy = np.mean(pts, axis=0).astype(int)
        cv2.polylines(frame, [pts.astype(int)], True, (0, 255, 0), 2)

        cv2.circle(frame, (cx, cy), 5, (255, 0, 0), -1)
        cv2.putText(frame, f"Center: ({cx}, {cy})", (cx + 10, cy - 10),
                    (cx + 10, cy - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        
    cv2.circle(frame, (mx, my), 5, (255, 0, 0), -1)
    error_x = mx - cx
    error_y = my - cy
cv2.putText(frame, f"E_x: {error_x}, E_y: {error_y}", 
            (0, 15),cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 0), 2)
    # --- ArUco Detection ---
    corners, ids, _ = aruco_detector.detectMarkers(frame)

    if ids is not None:
        cv2.aruco.drawDetectedMarkers(frame, corners, ids)

        for marker_id in ids.flatten():
            print("ArUco ID:", marker_id)
            #centro aruco
            cx, cy = np.mean(pts, axis=0).astype(int)
            

            frente_x, frente_y =(pts[1]+ pts[2])/2
            thetha_actual = math.atan2((cy-frente_y),(cx-frente_x))

            thetha_deg = np.rad2deg(thetha_actual)
            cv2.line(frame, (int(frente_x),int(frente_y)), (cx, cy), (0, 127, 0), thickness=2, lineType=cv2.LINE_AA)
            cv2.putText(frame,f"Thetha {marker_id}: ({thetha_actual})", 
                                                (0,80),cv2.FONT_HERSHEY_SIMPLEX,
                                                  0.5, (255, 0, 0), 2)

            #convertir a velocidad robot
            thetha_desea = math.atan2(Vy/Vx)
            dif_thetha = thetha_desea - thetha_actual
            #PASA POR UN P
            w=Kp_thetha*dif_thetha
            V = math.hypot(Vx, Vy) # unidades pixeles por segundo
            wheel_left=(V-L*w)/r
            wheel_right=(V+L*w)/r

            if bt is not None:
                #crear mensaje
                mensaje=f"{wheel_left},{wheel_right}\n"
                bt.write(mensaje.encode("ascii"))
    



            #error con respecto al centro de la pantalla
            error_x=mx-cx
            error_y=my-cy
            #tiempo transcurrido del calculo de error
            actual=time.time()
            dif_tiempo = actual - anterior
            anterior = actual
            #calcula la derivada del error
            derivada_x =(error_x - error_x_ant)/dif_tiempo
            error_x_ant=error_x
            derivada_y =(error_y - error_y_ant)/dif_tiempo
            error_y_ant=error_y
            #calcula la integral del error
            integral_x = integral_x + error_x*dif_tiempo
            integral_y = integral_y + error_y*dif_tiempo
            #calcula la velocidad lineal para moverse
            vx=error_x*kp + kd*derivada_x
            Vy=error_y*kp +kd*derivada_y
            cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1)

            cv2.line(frame, (mx, my), (cx, cy), 
                    (127, 127, 127), 2, thickness=2, lineType=cv2.LINE_AA,)
            cv2.putText(frame,f"ID {marker_id}: ({cx}, {cy})", 
                        (cx + 10, cy - 10),cv2.FONT_HERSHEY_SIMPLEX,
                          0.5, (255, 0, 0), 2)

    cv2.imshow("QR + ArUco Detector", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
bt.close()
cv2.destroyAllWindows()