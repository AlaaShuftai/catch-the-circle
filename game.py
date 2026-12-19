import cv2
import random
import time
from cvzone.HandTrackingModule import HandDetector


# Game settings
GAME_TIME = 30  # seconds
WIDTH = 640
HEIGHT = 480
cap = cv2.VideoCapture(0)

cap.set(3, WIDTH)
cap.set(4,HEIGHT)



# Initialize hand detector (only track one hand for simplicity)
detector = HandDetector(detectionCon=0.8, maxHands=1)

# Game variables
score = 0
game_started = False
game_over = False
start_time = 0
time_left = GAME_TIME

# Circle properties
circle_x = 0
circle_y = 0
circle_radius = 30

# Create the first circle
def create_circle():
    global circle_x, circle_y
    # Make sure circle is fully inside the frame
    circle_x = random.randint(circle_radius, WIDTH - circle_radius)
    circle_y = random.randint(circle_radius, HEIGHT - circle_radius)

create_circle()

# Main game loop
while True:
    # Get the current frame from webcam
    success, img = cap.read()
    if not success:
        print("Can't receive frame from camera. Exiting...")
        break
    
    # Flip image horizontally for a more natural experience
    img = cv2.flip(img, 1)
    
    # Detect hands
    hands, img = detector.findHands(img, flipType=False)
    
    # Game logic
    if game_started and not game_over:
        # Draw the target circle
        cv2.circle(img, (circle_x, circle_y), circle_radius, (0, 255, 0), cv2.FILLED)
        
        # Update time left
        time_left = max(0, GAME_TIME - (time.time() - start_time))
        
        # Check if time's up
        if time_left <= 0:
            game_over = True
            game_started = False
        
        # Check for hand detection and circle collision
        if hands:
            hand = hands[0]  # Get the first hand
            # Get index fingertip position (landmark 😍
            fingertip = hand["lmList"][8][:2]
            
            # Calculate distance between fingertip and circle center
            distance = detector.findDistance(fingertip, (circle_x, circle_y))[0]
            
            # If finger is touching or inside the circle
            if distance <= circle_radius:
                score += 1
                # Flash the circle in a different color
                cv2.circle(img, (circle_x, circle_y), circle_radius, (255, 0, 255), cv2.FILLED)
                # Create a new circle
                create_circle()
    
    # Display score and time
    cv2.putText(img, f"Score: {score}", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 
                1, (255, 255, 255), 2)
    cv2.putText(img, f"Time: {int(time_left)}s", (20, 100), cv2.FONT_HERSHEY_SIMPLEX, 
                1, (255, 255, 255), 2)
    
    # Display instructions based on game state
    if not game_started and not game_over:
        # Game hasn't started yet
        cv2.putText(img, "Press 's' to start", (150, HEIGHT//2), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    elif game_over:
        # Game over screen
        cv2.putText(img, "GAME OVER!", (WIDTH//2 - 100, HEIGHT//2 - 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)
        cv2.putText(img, f"Final Score: {score}", (WIDTH//2 - 100, HEIGHT//2), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.putText(img, "Press 'r' to restart", (WIDTH//2 - 100, HEIGHT//2 + 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    
    # Show the image
    cv2.imshow("Catch the Circle", img)
    
    # Handle keyboard input
    key = cv2.waitKey(1)
    if key == ord('q'):
        break
    elif key == ord('s') and not game_started and not game_over:
        # Start the game
        game_started = True
        score = 0
        start_time = time.time()
        time_left = GAME_TIME
        create_circle()
    elif key == ord('r') and game_over:
        # Restart the game
        game_started = True
        game_over = False
        score = 0
        start_time = time.time()
        time_left = GAME_TIME
        create_circle()

# Clean up
cap.release()
cv2.destroyAllWindows()

   # cv2.imshow("Image", img)
    #cv2.waitKey(1)

