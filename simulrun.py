import subprocess
import threading

lbThread = threading.Thread(target=subprocess.run, args=(['python', 'lb.py'],))
server1Thread = threading.Thread(target=subprocess.run, args=(['python', 'server1.py'],))
server2Thread = threading.Thread(target=subprocess.run, args=(['python', 'server2.py'],))

lbThread.start()
server1Thread.start()
server2Thread.start()

lbThread.join()
server1Thread.join()
server2Thread.join()
