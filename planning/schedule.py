"""The staggered schedule: when each of ten jobs' six messages arrive in the shared chat of 60 messages. No model calls."""
END = [41, 45, 43, 49, 47, 53, 51, 57, 55, 59]; START = [0, 2, 4, 6, 8, 11, 13, 15, 17, 19]
MSG = [[s+(e-s)*m/5+(((k*7+m*5) % 3)-1)*.6*(0 < m < 5) for m in range(6)] for k, (s, e) in enumerate(zip(START, END))]
order = sorted((x, k) for k, r in enumerate(MSG) for x in r)
opened = [sum(r[0] <= x <= r[5] for r in MSG) for x, _ in order]
inside = [sum(r[0] < x < r[5] for x, _ in order)-4 for r in MSG]          # other jobs' messages between a job's first and last
if __name__ == "__main__":
    print("open jobs at each message:", opened)
    print(f"all ten open at {opened.count(10)} of 60 messages, eight or more at {sum(o >= 8 for o in opened)}")
    print(f"other jobs' messages inside one job's life: mean {sum(inside)/10:.1f} of 60, share {sum(inside)/600:.2f}, range {min(inside)} to {max(inside)}")
    print(f"job switches between neighbouring messages: {sum(a[1] != b[1] for a, b in zip(order, order[1:]))} of 59")
