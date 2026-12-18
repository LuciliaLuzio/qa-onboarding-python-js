"""Exercise 2: import and reuse.

Read part4_tools.py first. Import what you need from it at the top of this
file. Do not copy its code here.

make_titles(count)
    Returns a list of `count` titles, numbered from 1, made with make_title().
    make_titles(3)  ->  ["Generated ticket 1", "Generated ticket 2", "Generated ticket 3"]
    make_titles(0)  ->  []

is_known_priority(priority)
    True when priority is in PRIORITIES, otherwise False.
    is_known_priority("high")    ->  True
    is_known_priority("urgent")  ->  False

priority_counts(count)
    Calls pick_priority() for the numbers 1 to `count` and returns a dict
    with how many times each priority came up. A priority that never came
    up is left out.
    priority_counts(6)  ->  {"low": 2, "medium": 2, "high": 1, "critical": 1}
    priority_counts(2)  ->  {"low": 1, "medium": 1}
"""

import part4_tools


def make_titles(count):
    titles = []
    for number in range(1, count + 1):
        titles.append(part4_tools.make_title(number))

    return titles


def is_known_priority(priority):

    if priority.lower() in part4_tools.PRIORITIES:
        return True
    else:
        return False


def priority_counts(count):
    priorities = {}
    for number in range(1, count + 1):
        priority = part4_tools.pick_priority(number)
        if priority in priorities:
            priorities[priority] = priorities[priority] + 1
        else:
            priorities[priority] = 1
    return priorities


# When your functions exist, remove the "# " from the start of the lines below and run
# this file. They run only when you run the file, not when the checks import it.
if __name__ == "__main__":
    print(make_titles(6))
    print(is_known_priority("Low"))
    print(priority_counts(6))
