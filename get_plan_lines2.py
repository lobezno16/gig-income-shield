with open('frontend/src/pages/worker/Registration.tsx', 'r') as f:
    lines = f.readlines()
    for i, line in enumerate(lines):
        if 'className="touch-target"' in line:
            print(f"Line {i+1}: {line.strip()}")
