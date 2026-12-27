for i in $(seq 40); do vx/bin/python gvm.py "$@" && exit 0; echo RIPROVO; sleep 1; done
