import time, random

def print_environment(env):
    ...

def has_dirty_spots(env):
    ...

def get_available_directions(env, r, c):
    ...

def choose_direction(dirs):
    return random.choice(dirs)
env = [['-','D','-'], ['-','D','-']]
r, c = 0, 0
env[r][c] = 'V'
print_environment(env)

while has_dirty_spots(env):
    time.sleep(0.4)
    dirs = get_available_directions(env, r, c)
    direction = choose_direction(dirs)
    env[r][c] = '-'
    if direction == 'up': r -= 1
    elif direction == 'down': r += 1
    elif direction == 'right': c += 1
    else: c -= 1
    env[r][c] = 'V'
    print_environment(env)

print('All spots are cleaned') 