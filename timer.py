import curses
import time


BIG = {
"0": [" ███ ","█   █","█   █","█   █"," ███ "],
"1": ["  █  "," ██  ","  █  ","  █  "," ███ "],
"2": [" ███ ","█   █","  ██ "," █   ","█████"],
"3": ["████ ","    █"," ███ ","    █","████ "],
"4": ["█  █ ","█  █ ","█████","   █ ","   █ "],
"5": ["█████","█    ","████ ","    █","████ "],
"6": [" ███ ","█    ","████ ","█   █"," ███ "],
"7": ["█████","    █","   █ ","  █  ","  █  "],
"8": [" ███ ","█   █"," ███ ","█   █"," ███ "],
"9": [" ███ ","█   █"," ████","    █"," ███ "],
":": ["     ","  █  ","     ","  █  ","     "]
}

def big_digit(stdscr, text, y, x, color):
    for row in range(5):
        line = ""
        for ch in text:
            line += BIG[ch][row] + "  "
        stdscr.addstr(y + row, x, line, curses.color_pair(color))

def format_time(t):
    return f"{t//60:02}:{t%60:02}"

def timer(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)

    # Colors
    curses.start_color()
    curses.init_pair(1, curses.COLOR_CYAN, curses.COLOR_BLACK)   # main digits
    curses.init_pair(2, curses.COLOR_GREEN, curses.COLOR_BLACK)  # running
    curses.init_pair(3, curses.COLOR_YELLOW, curses.COLOR_BLACK) # paused
    curses.init_pair(4, curses.COLOR_RED, curses.COLOR_BLACK)    # blinking final 10 sec
    curses.init_pair(5, curses.COLOR_WHITE, curses.COLOR_BLUE)   # title

    minutes = 5
    seconds = 0
    total = minutes*60 + seconds
    remaining = total
    running = False

    last_tick = time.time()

    while True:
        now = time.time()
        # Countdown logic
        if running and now - last_tick >= 1:
            remaining -= 1
            last_tick = now
            if remaining < 0:
                remaining = 0
                running = False

        stdscr.erase()

        # Title
        stdscr.attron(curses.color_pair(5))
        stdscr.addstr(1, 2, " ASCII TERMINAL TIMER ".center(50))
        stdscr.attroff(curses.color_pair(5))

        # Controls
        stdscr.addstr(3, 2, "Keys: s=start  p=pause  r=reset  t=set time  q=quit")

        # State
        color_state = 2 if running else 3
        stdscr.addstr(5, 2, f"State: {'RUNNING' if running else 'PAUSED'}", curses.color_pair(color_state))

        # Color for time
        if remaining <= 10 and running:
            color = 4      # blinking red
        else:
            color = 1      # cyan

        # Blinking effect
        if remaining <= 10 and running:
            if int(time.time() * 2) % 2 == 0:   # toggle
                color = 4
            else:
                color = 1

        # Big digits
        big_digit(stdscr, format_time(remaining), 7, 5, color)

        stdscr.refresh()

        key = stdscr.getch()
        if key == ord('s'):
            running = True
        elif key == ord('p'):
            running = False
        elif key == ord('r'):
            running = False
            remaining = total

        # Custom timer input
        elif key == ord('t'):
            running = False
            stdscr.nodelay(False)
            curses.echo()

            # Ask for minutes
            stdscr.addstr(15, 2, "Minutes: ")
            try:
                m = int(stdscr.getstr().decode())
            except:
                m = minutes

            # Ask for seconds
            stdscr.addstr(16, 2, "Seconds: ")
            try:
                s = int(stdscr.getstr().decode())
            except:
                s = seconds

            minutes, seconds = m, s
            total = minutes * 60 + seconds
            remaining = total

            curses.noecho()
            stdscr.nodelay(True)

        elif key == ord('q'):
            return

        time.sleep(0.05)

def main():
    curses.wrapper(timer)

if __name__ == "__main__":
    main()
