import json
from pathlib import Path
from datetime import date

DATA = Path('okr_ledger.json')

def load():
    if DATA.exists():
        return json.loads(DATA.read_text(encoding='utf-8'))
    return {'objectives': [], 'tasks': []}

def save(data):
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')

def add_objective(title):
    data = load()
    data['objectives'].append({'title': title, 'progress': 0, 'created': str(date.today())})
    save(data)
    print(f'OKR added: {title}')

def add_task(title, tokens=0):
    data = load()
    data['tasks'].append({'title': title, 'tokens': tokens, 'done': False})
    save(data)
    print(f'Task added: {title} ({tokens} tokens)')

def report():
    data = load()
    print('=== AI Team Ledger ===')
    for i, obj in enumerate(data['objectives'], 1):
        title = obj['title']
        progress = obj['progress']
        print(f'{i}. {title} - {progress}%')
    total = sum(t['tokens'] for t in data['tasks'])
    done = sum(1 for t in data['tasks'] if t['done'])
    task_count = len(data['tasks'])
    print(f'Tasks: {task_count} total, {done} done')
    print(f'Token usage: {total}')

def main():
    import sys
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'report'
    if cmd == 'okr' and len(sys.argv) > 2:
        add_objective(' '.join(sys.argv[2:]))
    elif cmd == 'task' and len(sys.argv) > 2:
        add_task(' '.join(sys.argv[2:]))
    else:
        report()

if __name__ == '__main__':
    main()