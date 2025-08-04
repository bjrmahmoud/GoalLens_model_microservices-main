def get_center_of_bbox(bbox):
    """
    Calculate the center point of a bounding box.

    Args:
        bbox (tuple): A tuple (x1, y1, x2, y2) representing the bounding box coordinates.

    Returns:
        tuple: The (x, y) coordinates of the center.
    """
    x1, y1, x2, y2 = bbox
    return int((x1 + x2) / 2), int((y1 + y2) / 2)

def get_bbox_width(bbox):
    """
    Calculate the width of a bounding box.

    Args:
        bbox (tuple): A tuple (x1, y1, x2, y2) representing the bounding box coordinates.

    Returns:
        int: The width of the bounding box.
    """
    return bbox[2] - bbox[0]

def measure_distance(p1, p2):
    """
    Calculate the Euclidean distance between two points.

    Args:
        p1 (tuple): The (x, y) coordinates of the first point.
        p2 (tuple): The (x, y) coordinates of the second point.

    Returns:
        float: The Euclidean distance between p1 and p2.
    """
    return ((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2)**0.5

def measure_xy_distance(p1, p2):
    """
    Calculate the horizontal and vertical distances between two points.

    Args:
        p1 (tuple): The (x, y) coordinates of the first point.
        p2 (tuple): The (x, y) coordinates of the second point.

    Returns:
        tuple: The (x, y) distances between the points.
    """
    return p1[0]-p2[0],p1[1]-p2[1]

def get_foot_position(bbox):
    """
    Calculate the foot position (bottom-center) of a bounding box.

    Args:
        bbox (tuple): A tuple (x1, y1, x2, y2) representing the bounding box coordinates.

    Returns:
        tuple: The (x, y) coordinates of the foot position.
    """
    x1, y1, x2, y2 = bbox
    return int((x1+x2)/2),int(y2)
