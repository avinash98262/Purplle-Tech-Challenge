from deep_sort_realtime.deepsort_tracker import DeepSort

class FrameTracker:
    def __init__(self):
        self.tracker = DeepSort(
            max_age=30,
            n_init=3,
            nms_max_overlap=1.0,
            max_cosine_distance=0.2,
            nn_budget=None,
            override_track_class=None,
            clock=None
        )

    def update_tracks(self, detections, frame):
        tracks = self.tracker.update_tracks(detections, frame=frame)
        active_tracks = {}
        
        for track in tracks:
            if not track.is_confirmed():
                continue
            track_id = track.track_id
            ltrb = track.to_ltrb()
            active_tracks[track_id] = {
                "bbox": [int(ltrb[0]), int(ltrb[1]), int(ltrb[2]), int(ltrb[3])]
            }
        return active_tracks