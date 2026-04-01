from scheduler import fcfs, sstf, scan, cscan
from ml_model import train_model, predict_seek_time
from utils import parse_input

def run():
    print("1. Train Model")
    print("2. Test Scheduling")
    choice = input("Enter choice: ")

    if choice == "1":
        train_model()

    elif choice == "2":
        req = input("Enter request sequence (e.g. [98,183,37]): ")
        head = int(input("Enter head position: "))

        requests = parse_input(req)

        print("\n--- Traditional Algorithms ---")
        print("FCFS:", fcfs(requests, head))
        print("SSTF:", sstf(requests, head))
        print("SCAN:", scan(requests, head))
        print("C-SCAN:", cscan(requests, head))

        print("\n--- ML Prediction ---")
        print("Predicted Seek Time:", predict_seek_time(requests, head))


if __name__ == "__main__":
    run()