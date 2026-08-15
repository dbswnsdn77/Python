import matplotlib.pyplot as plt
import matplotlib.animation as animation
import random


def select_sort(arr):
    n = len(arr)
    for i in range(n):
        x = i
        for j in range(i + 1, n):
            yield arr, j, x
            if arr[j] < arr [x]:
                x = j
        arr[i], arr[x] = arr[x], arr[i]
        yield arr, i, x

N = 20
array = list(range(1, N + 1))
random.shuffle(array)

frame = select_sort(array)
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
                             
