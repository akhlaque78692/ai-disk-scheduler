def fcfs(requests, head):
    seek_time = 0
    for req in requests:
        seek_time += abs(head - req)
        head = req
    return seek_time


def sstf(requests, head):
    requests = requests.copy()
    seek_time = 0

    while requests:
        closest = min(requests, key=lambda x: abs(x - head))
        seek_time += abs(head - closest)
        head = closest
        requests.remove(closest)

    return seek_time


def scan(requests, head, disk_size=200):
    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]

    left.sort(reverse=True)
    right.sort()

    seek_time = 0

    for r in right:
        seek_time += abs(head - r)
        head = r

    seek_time += abs(head - (disk_size - 1))
    head = disk_size - 1

    for r in left:
        seek_time += abs(head - r)
        head = r

    return seek_time


def cscan(requests, head, disk_size=200):
    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]

    left.sort()
    right.sort()

    seek_time = 0

    for r in right:
        seek_time += abs(head - r)
        head = r

    seek_time += abs(head - (disk_size - 1))
    head = 0

    for r in left:
        seek_time += abs(head - r)
        head = r

    return seek_time