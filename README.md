# 🖥️ 32-Bit CPU Simulator

An interactive, Python-based simulator that models the execution of a custom 32-bit CPU instruction set architecture. It processes basic arithmetic operations, manages General Purpose Registers (GPRs), enforces hardware-level bit constraints, and tracks performance metrics like CPI (Cycles Per Instruction).

## ✨ Features

- **Interactive CLI:** A REPL (Read-Eval-Print Loop) environment to type instructions and see register states update in real-time.
- **32-Bit Architecture:** Automatically enforces 32-bit integer limits, simulating realistic integer overflow and underflow scenarios.
- **Clock Cycle Tracking:** Simulates hardware processing time by assigning different clock cycle costs to different operations (e.g., division takes longer than addition).
- **Performance Reporting:** Calculates total clocks, total instructions, and the average CPI upon program halt.
- **Exception Handling:** Built-in safeguards against hardware exceptions like division by zero, invalid registers, and unknown opcodes.

## 🧠 Instruction Set Architecture (ISA)

The CPU features 8 General Purpose Registers (`r0` through `r7`) and supports the following operations.

_Format: `[opcode] [register] [value/register]`_

| Opcode | Description                         | Clock Cycles | Example     |
| :----- | :---------------------------------- | :----------: | :---------- |
| `mov`  | Moves a value into a register       |      1       | `mov r1 50` |
| `add`  | Adds a value to a register          |      1       | `add r1 25` |
| `sub`  | Subtracts a value from a register   |      1       | `sub r2 10` |
| `mul`  | Multiplies a register by a value    |      4       | `mul r3 2`  |
| `div`  | Divides a register by a value       |      10      | `div r1 3`  |
| `end`  | Halts the CPU and prints the report |      1       | `end 0 0`   |

## 🚀 Getting Started

Follow these instructions to run the simulator on your local machine.

### Prerequisites

- [Python 3](https://www.python.org/downloads/) installed. No external libraries or dependencies are required.

### Installation & Execution

1. **Clone the repository:**
   ```bash
   git clone https://github.com/pmnoia/cpu-32bit-simulator.git
   ```
2. **Navigate to the project directory\*:**

   ```bash
   cd cpu-32bit-simulator
   ```

3. **Run:**
   ```bash
   python3 cpu_simulator.py
   ```

# cpu-32bit-simulator
