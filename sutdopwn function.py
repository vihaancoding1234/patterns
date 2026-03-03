def shutdown(a):
    if a == "yes":
        print("Shutting down")
    elif a == "no":
        print("Shutdown aborted")
    else:
        print("Sorry")

shutdown("yes")