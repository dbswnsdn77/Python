import matplotlib.pyplot as plt
import matplotlib.animation as animation
import random



def merge_sort(arr):

    def _merge_sort(sub_arr, start):
        if len(sub_arr) < 2:
            return sub_arr

        mid = len(sub_arr) // 2

        left = yield from _merge_sort(sub_arr[:mid], start)
        right = yield from _merge_sort(sub_arr[mid:], start + mid)

        merged = []
        l = h = 0

        while l < len(left) and h < len(right):

            if left[l] < right[h]:
                merged.append(left[l])
                l += 1
            else:
                merged.append(right[h])
                h += 1

            arr[start:start+len(merged)] = merged
            yield arr.copy(), start + l - 1, start + h - 1

        merged += left[l:]
        merged += right[h:]

        arr[start:start+len(merged)] = merged
        yield arr.copy(), start, start

        return merged

    yield from _merge_sort(arr, 0)




        


N = 20
array = list(range(1, N + 1))
random.shuffle(array)

frame = merge_sort(array)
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
                             
