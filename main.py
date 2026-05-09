import os

def setup_cyber_env():
    directories = ['data', 'outputs', 'figures']
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
    print("Cyber-Human Risk Environment is ready.")

if __name__ == "__main__":
    setup_cyber_env()