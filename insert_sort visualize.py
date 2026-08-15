import matplotlib.pyplot as plt
import matplotlib.animation as animation
import random


def insert_sort(arr):
    n = len(arr)

    pos = 1 #pos starts at 1 
    while pos < n: 
        scan = pos
        while scan > 0:

            yield arr, scan, scan-1
            if arr[scan] < arr[scan - 1]:
                arr[scan], arr[scan - 1] = arr[scan - 1], arr[scan]
                yield arr, scan, scan-1
       
            else:
                break
            scan -= 1
        
        pos += 1 
        


N = 20
array = list(range(1, N + 1))
random.shuffle(array)

frame = insert_sort(array)
fig, ax = plt.subplots()
ax.set_title("Sort Algorithm")
ax.axis('off') #눈금 숨김
bars = ax.bar(range(len(array)), array, align="edge", color="pink")
text = ax.text(0, 1, "", transform=ax.transAxes)
iteration = [0]

def update(data):
    arr, idx1, idx2 = data

    # 막대 높이, 색상 설정
    for b, v in zip(bars, arr):
        b.set_height(v)
        b.set_color('pink')

    #비교 중인 막대 강조
        bars[idx1].set_color('red')
        bars[idx2].set_color('red')

    #연산 횟수
        iteration[0] += 1
        text.set_text(f"Operations : {iteration[0]}")

    return bars

anim = animation.FuncAnimation(
    fig,
    func = update,
    frames = frame,
    interval = 60,
    repeat = False,
    cache_frame_data = False
)

plt.show()
                             
