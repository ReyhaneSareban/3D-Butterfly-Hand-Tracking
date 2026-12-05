
from hand_tracking import HandTracking
from butterfly_app import ButterflyApp

tracker = HandTracking()
app = ButterflyApp()


def update_hand(task):

    position, frame = tracker.get_hand_position()
    app.update_background(frame)

    if position is not None:
        x, y, z, pinch, angle = position
        app.move_butterfly(x, y, z, pinch, angle)

    return task.cont
app.taskMgr.add(update_hand, "hand_tracking")


try:
    app.run()
finally:
    tracker.release()
