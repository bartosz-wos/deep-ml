def step_time(work, bytes_moved, compute_speed, memory_speed):
    compute_time = work / compute_speed
    memory_time = bytes_moved / memory_speed
    return max(compute_time, memory_time)