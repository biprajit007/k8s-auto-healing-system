import json, argparse

def main(path):
    events = json.load(open(path))
    counts = {}
    for e in events:
        key = f"{e['namespace']}/{e['deployment']}"
        if e['reason'] in {'CrashLoopBackOff','OOMKilled','ImagePullBackOff'}:
            counts[key] = counts.get(key, 0) + 1
    for key, count in counts.items():
        action = 'observe'
        if count >= 3:
            action = 'rollout-restart'
        print({'workload': key, 'failure_count': count, 'action': action})

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--events', required=True); args = ap.parse_args(); main(args.events)
