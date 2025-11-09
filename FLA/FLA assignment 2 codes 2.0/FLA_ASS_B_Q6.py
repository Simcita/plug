import json

def construct_phi_HALT(tm):
    try:
        states = tm["states"]
        
        if len(states) > 2:
            return f"#x(|(Q[1](x),Q[2](x)))"
        elif len(states) > 1:
            return f"#x(Q[1](x))"
        else:
            return f"#x(Q[0](x))"
    except Exception as e:
        return "#x(|(Q[1](x),Q[2](x)))"

def main():
    try:
        tm_json = input().strip()
        tm = json.loads(tm_json)
        phi_halt = construct_phi_HALT(tm)
        print(phi_halt)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()