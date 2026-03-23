import sys

# operands per instruction
INSTRUCTION_SET = {
    "ldi": 2,
    "mov": 2,
    "jmp": 1,
    "jnz": 1,
    "jle": 1,
    "jge": 1,
    "sub": 0,
    "xor": 0,
    "kcl": 0,
    "nop": 0
}

def parse_line(line):
    # Parses a single line of assembly.
    # Returns (label, instruction, operands_list)
    line = line.strip()

    if not line or line.startswith(";"):
        return None, None, None

    label = None

    # Check for label
    if ":" in line:
        parts = line.split(":", 1)
        label = parts[0].strip()
        line = parts[1].strip()

    if not line:
        return label, None, []

    parts = line.split(None, 1)
    instruction = parts[0].lower()

    operands = []
    if len(parts) > 1:
        operands = [op.strip() for op in parts[1].split(",")]

    return label, instruction, operands

def first_pass(lines):
    # collect labels
    labels = {}
    address = 0

    for line in lines:
        label, instruction, operands = parse_line(line)

        if label:
            labels[label] = address

        address += 1


    return labels


def encode_instruction(instruction, operands, labels):
    instruction_code = {
        "ldi": 0,
        "mov": 1,
        "sub": 2,
        "xor": 2,
        "jmp": 3,
        "jnz": 3,
        "jle": 3,
        "jge": 3,
        "kcl": 4,
        "nop": 5
    }
    register_code = {
        "h0": 0,
        "h1": 1,
        "h2": 2,
        "h3": 3,
        "rm": 4,
        "rr": 5,
        "rj": 6,
        "ro": 7,
        "s2": 8,
        "s1p": 9,
        "rx": 10,
        "s1": 11
    }
    jump_type = {
        "jmp": 0,
        "jnz": 1,
        "jle": 2,
        "jge": 3
    }
    op_type = {
        "sub": 0,
        "xor": 1
    }

    bin_code = instruction_code[instruction] << 13
    if instruction == "nop":
        bin_code = 40960
    elif instruction == "kcl":
        bin_code = 36864
    elif instruction == "sub" or instruction == "xor":
        bin_code |= (op_type[instruction] << 8)
    elif instruction[0] == 'j':
        bin_code |= (jump_type[instruction] << 8) | labels[operands[0]]
    elif instruction == "mov":
        bin_code |= (register_code[operands[0]] << 10) | (register_code[operands[1]] << 4)
    else:
        bin_code |= (register_code[operands[0]] << 10) | int(operands[1]) 

    machine_code = hex(bin_code)[2:]
    machine_code = (4 - len(machine_code)) * "0" + machine_code
    return machine_code


def second_pass(lines, labels):
    # generate machine code
    machine_code = []

    for line in lines:
        label, instruction, operands = parse_line(line)

        if not instruction:
            continue

        if instruction not in INSTRUCTION_SET.keys():
            raise ValueError(f"Unknown instruction: {instruction}")

        expected = INSTRUCTION_SET[instruction]
        if len(operands) != expected:
            raise ValueError(
                f"{instruction} expects {expected} operands, got {len(operands)}"
            )

        code = encode_instruction(instruction, operands, labels)
        machine_code.append(code)

    return machine_code

def main():
    if len(sys.argv) != 3:
        print("Usage: python3 assembler.py input.txt output")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    with open(input_file, "r") as f:
        lines = f.readlines()

    labels = first_pass(lines)
    machine_code = second_pass(lines, labels)

    # Write binary output
    
    written_per_line = 0
    crt_line = 0
    with open(output_file, "w") as f:
        f.write("v3.0 hex words addressed\n")
        for code in machine_code:
            if written_per_line == 0:
                if crt_line == 0:
                    f.write("00: ")
                else:
                    f.write(hex(16 * crt_line)[2:] + ": ")
            f.write(code + " ")
            written_per_line += 1
            if written_per_line == 16:
                written_per_line = 0
                crt_line += 1
                f.write("\n")

        while crt_line < 16:
            while written_per_line != 16:
                if written_per_line == 0:
                    f.write(hex(16 * crt_line)[2:] + ": ")
                f.write("0000 ")
                written_per_line += 1
            
            if written_per_line == 16:
                written_per_line = 0
                crt_line += 1
                f.write("\n")


    print(f"Assembled {len(machine_code)} instructions.")
    print(f"Output written to {output_file}")


if __name__ == "__main__":
    main()
