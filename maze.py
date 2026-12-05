import random
import matplotlib.pyplot as plt
import tkinter as tk
#maze inputs
def mazeinput(A):
 n = int(input("Enter the number of rows in maze: "))
 m = int(input("Enter the number of columns in maze: "))

 print("\nEnter the maze:")
 print("S = Start")
 print("G = Goal")
 print(". = Path")
 print("# = Wall\n")

 
 for i in range(n):
     while True:
      row = input(f"Enter row {i+1}: ")
      if len(row)==m:
        A.append(list(row))
        break
      else:
        print(f"Please enter exactly {m} characters.")
 return n,m
def mazeoutput(A):
 for row in A:
     for cell in row:
         print(cell,end = " ")
     print()


def get_valid_moves(A,x,y,n,m,moves):
  valid_moves = []
  for direction in moves:
    dx,dy = moves[direction]

    newx = x + dx
    newy = y + dy

    if newx<0 or newx >= n or newy<0 or newy>=m:
      continue

    if A[newx][newy]=='#':
      continue

    valid_moves.append(direction)

  return valid_moves

def choose_action(q_table,x,y,valid_moves,moves,epsilon):
  if random.random()<epsilon:
    return random.choice(valid_moves)

  q_values = {}

  for move in valid_moves:
    action_index = list(moves).index(move)
    q_values[move] = q_table[x][y][action_index]
  best_q = max(q_values.values())

  best_moves = [
    move for move in valid_moves
    if q_values[move] == best_q
  ]

  return random.choice(best_moves)

def update_q(q_table,x,y,moves_index,reward,newx,newy,next_valid_moves,alpha,gamma,A):
   old_q = q_table[x][y][moves_index]

   if A[newx][newy] == 'G':
     future_q = 0
   elif len(next_valid_moves)==0:
     future_q = 0
   else:
     future_q = max(q_table[newx][newy][list(moves).index(move)]for move in next_valid_moves)
   new_q = old_q + alpha*(reward + gamma*future_q - old_q)
   q_table[x][y][moves_index] = new_q

def test_agent(A,q_table,start_x,start_y,n,m,moves,max_steps):
  x,y = start_x,start_y
  for step in range(max_steps):
    print(f"\nStep {step}: ({x},{y})")
    for i in range(n):
      for j in range(m):
        print("A" if (i==x and j == y) else A[i][j], end=" ")
      print()
    if A[x][y] == "G":
      print(f"Reached goal in {step} step!")
      return 
    valid_moves = get_valid_moves(A,x,y,n,m,moves)
    if not valid_moves:
      print("Agent is stuck!")
      return 

    direction = choose_action(q_table,x,y,valid_moves,moves,epsilon=0)
    dx,dy = moves[direction]
    x,y = x + dx,y + dy
  print("Did not reach the goal.")

def create_maze_window(A, n, m, start_x, start_y,q_table,moves):

    root = tk.Tk()
    root.title("Q-Learning Maze Runner")

    cell_size = 60

    canvas = tk.Canvas(
        root,
        width=m * cell_size,
        height=n * cell_size
    )

    canvas.pack()
    status = tk.Label(
      root,
      text = "Agent is ready!",
      font = ("Arial",14)
    )
    status.pack(pady=10)
    
    for i in range(n):
        for j in range(m):

            x1 = j * cell_size
            y1 = i * cell_size

            x2 = x1 + cell_size
            y2 = y1 + cell_size

            if A[i][j] == '#':
                color = "black"

            elif A[i][j] == 'S':
                color = "green"

            elif A[i][j] == 'G':
                color = "red"

            else:
                color = "white"

            canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=color,
                outline="gray"
            )
    agent = canvas.create_oval(
      start_y*cell_size + 10,
      start_x*cell_size + 10,
      start_y*cell_size + 50,
      start_x*cell_size + 50,
      fill = "blue"

    )
        
    x = start_x
    y = start_y

    steps = 0
    total_reward = 0
    after_id = None

    def move_agent():

        nonlocal x, y, steps, total_reward,after_id

        if after_id is not None:
           root.after_cancel(after_id)
           after_id = None
        
        if A[x][y] == 'G':
            status.config(
                text=f"Goal reached! Steps: {steps}, Reward: {total_reward}"
            )
            return

        
        valid_moves = get_valid_moves(
            A, x, y, n, m, moves
        )

        if not valid_moves:
            status.config(text="Agent is stuck!")
            return

        
        direction = choose_action(
            q_table, x, y, valid_moves, moves, epsilon=0
        )

        dx, dy = moves[direction]

        x = x + dx
        y = y + dy

        steps += 1

        
        if A[x][y] == 'G':
            reward = 100
        else:
            reward = -1

        total_reward += reward

        
        canvas.coords(
            agent,
            y * cell_size + 10,
            x * cell_size + 10,
            y * cell_size + 50,
            x * cell_size + 50
        )

        status.config(
            text=f"Steps: {steps} | Reward: {total_reward}"
        )

        
        if A[x][y] == 'G':
            status.config(
                text=f"Goal reached! Steps: {steps}, Reward: {total_reward}"
            )
            return

        after_id = root.after(400, move_agent)


    def reset_agent():
       nonlocal x,y,steps,total_reward,after_id

       if after_id is not None:
          root.after_cancel(after_id)
          after_id = None

       x = start_x
       y = start_y

       steps = 0
       total_reward = 0

       canvas.coords(
        agent,
        y * cell_size + 10,
        x * cell_size + 10,
        y * cell_size + 50,
        x * cell_size + 50
       )
       status.config(text="Agent is ready!")
    
    start_button = tk.Button(
       root,
       text = "Start Agent",
       font = ("Arial",12),
       command=move_agent
    )
    start_button.pack(pady=10)

    reset_button = tk.Button(
    root,
    text="Reset",
    font=("Arial", 12),
    command=reset_agent
    )

    reset_button.pack(pady=10)

    root.mainloop()

A = []
n,m = mazeinput(A)
x = 0
y = 0
for i in range(n):
    for j in range(m):
      if A[i][j] == 'S':
        x = i
        y = j
        break
  
moves = {
   "w": (-1,0),
   "s": (1,0),
   "a": (0,-1),
   "d": (0,1)
}
q_table = [
  [
    [0,0,0,0] for j in range(m)
  ]for i in range(n)
]
steps = 0
max_steps = 100


alpha = 0.1
gamma = 0.9
episodes = 500
max_steps = 100
epsilon = 1.0
start_x = x
start_y = y

print("\n---BEFORE TRAINING---")
test_agent(A,q_table,start_x,start_y,n,m,moves,max_steps)
all_rewards = []
all_steps = []
all_successes = []
for episode in range(episodes):
  x = start_x
  y = start_y

  total_reward = 0
  for step in range(max_steps):
    if A[x][y] == "G":
      break

    valid_moves = get_valid_moves(A,x,y,n,m,moves)

    if len(valid_moves)==0:
      break

    direction = choose_action(q_table,x,y,valid_moves,moves,epsilon)

    dx,dy = moves[direction]
    newx = x+dx
    newy = y + dy

    if A[newx][newy] == 'G':
      reward = 100
    else:
      reward = -1

    next_valid_moves = get_valid_moves(A,newx,newy,n,m,moves)

    action_index = list(moves).index(direction)

    update_q(q_table,x,y,action_index,reward,newx,newy,next_valid_moves,alpha,gamma,A)

    total_reward += reward

    x = newx
    y = newy
  epsilon = max(0.05,epsilon*0.995)

  all_rewards.append(total_reward)
  all_steps.append(step)
  all_successes.append(1 if A[x][y] == 'G' else 0)
  
  if (episode+1)%50 == 0:
    print("Episode:",episode + 1,"Total reward:",total_reward) 


print("\n--- AFTER TRAINING ---")
test_agent(A,q_table,start_x,start_y,n,m,moves,max_steps)

plt.figure(figsize = (12,4))

plt.subplot(1,2,1)
plt.plot(all_rewards)
plt.title("Total Reward per Episode")
plt.xlabel("Episode")
plt.ylabel("Rewards")


plt.subplot(1,2,2)
plt.plot(all_steps)
plt.title("Steps Taken per Episode")
plt.xlabel("Episode")
plt.ylabel("Steps")

plt.tight_layout()
plt.show()

success_rate = (sum(all_successes)/episodes)*100
print(f"\nOverall Training Success Rate: {success_rate:.1f}%")

create_maze_window(A, n, m, start_x, start_y,q_table,moves)