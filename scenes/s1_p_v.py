import threading,os,time,sys
def dog():time.sleep(420);import faulthandler;faulthandler.dump_traceback(all_threads=True);sys.stdout.flush();os._exit(3)
threading.Thread(target=dog,daemon=True).start()
src=open('scenes/s1_2.py',encoding='utf8').read().replace('s.run()','sh("end");s.run()')
exec(compile(src,'scenes/s1_2.py','exec'))
