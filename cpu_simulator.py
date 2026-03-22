class CPU32Bit:
    def __init__(self):
        # Initialize 8 General Purpose Registers (GPRs)
        self.registers = {'r0': 0, 'r1': 0, 'r2': 0, 'r3': 0, 'r4': 0, 'r5': 0, 'r6': 0, 'r7': 0}

        # CPI Tracking
        self.total_clocks = 0
        self.instruction_count = 0

    def enforce_32bit(self, value):
        """Forces the math to stay within a 32-bit limit"""
        value = value & 0xFFFFFFFF
        if value >= 0x80000000:
            value -= 0x100000000
        return int(value)
    
    def execute(self):
        print("--- Welcome to the 32-Bit CPU Simulator! ---")
        print("Type an instruction (e.g., 'mov r1 3' or 'add r1 3').")
        print("Type 'end 0 0' when you are finished to see the report.\n")

        while True:
            # Get input from the user
            line = input("CPU> ").strip().lower()
    
            # If the user just pressed Enter without typing, ask again
            if not line:
                continue
            
            parts = line.split()
            opcode = parts[0]
    
            # Handle the end of the program
            if opcode == "end":
                self.instruction_count += 1
                self.total_clocks += 1
                print("\n>>> Halting CPU... <<<")
                self.print_report()
                break

            # Safety Net: Check if they typed exactly 3 things
            if len(parts) != 3:
                print("  ❌ ERROR!!! Please use the format: opcode register operand (Example: add r1 5)")
                continue

            register = parts[1]
            operand = parts[2]

            # FIX: Ensure the register actually exists!
            if register not in self.registers:
                print(f"  ❌ ERROR!!! '{register}' is not a valid register. Use r0-r7.")
                continue

            # Figure out if the source is a register or a raw number
            if operand in self.registers:
                val = self.registers[operand]
            else:
                # Check if they actually typed a number to prevent crashes
                if not operand.lstrip('-').isnumeric():
                    print(f"  ❌ ERROR!!! '{operand}' is not a valid number or register.")
                    continue
                val = int(operand)

            # # Track that we are running an instruction
            self.instruction_count += 1

            # Executing Math
            if opcode == "mov":
                self.registers[register] = val
                self.total_clocks += 1
                
            elif opcode == "add":
                self.registers[register] += val
                self.total_clocks += 1
                
            elif opcode == "sub":
                self.registers[register] -= val
                self.total_clocks += 1
                
            elif opcode == "mul":
                self.registers[register] *= val
                #self.registers['r7'] = self.registers[register] # r7 gets multiplication result
                self.total_clocks += 4 # Multiplication takes longer
                
            elif opcode == "div":
                if val == 0:
                    print("  ❌ ERROR!!! Hardware Exception: Cannot divide by zero!")
                    self.instruction_count -= 1 # Undo the count since it failed
                    continue
                    
                #self.registers['r7'] = self.registers[register] % val # r7 gets the remainder
                self.registers[register] = int(self.registers[register] / val)
                self.total_clocks += 10                    # Division is the slowest
    
            else:
                print(f"  ❌ ERROR!!! Unknown opcode '{opcode}'. Try mov, add, sub, mul, or div.")
                self.instruction_count -= 1 # Undo the count since it failed
                continue
            
            self.registers[register] = self.enforce_32bit(self.registers[register])

            # Print the result of the current step (showing only registers with data)
            active_registers = {k: v for k, v in self.registers.items() if v != 0}
            print(f"  ✅ SUCCESS -> Active Registers: {active_registers}")

    def print_report(self):
        # 6. Print the final grade/report
        print("\n--- Final CPI Report ---")
        print(f"Total Clocks:       {self.total_clocks}")
        print(f"Total Instructions: {self.instruction_count}")
        if self.instruction_count > 0:
            print(f"Average CPI:        {self.total_clocks / self.instruction_count:.2f}")

if __name__ == "__main__":
    # Test Cases: 
    
    # mov r1 50
    # add r1 25
    # div r1 3
    # end 0 0
    
    # mov r2 2147483647 (This is the absolute maximum positive 32-bit integer)
    # add r2 1
    # end 0 0

    # mov r3 10
    # div r3 0
    # end 0 0

    cpu = CPU32Bit()
    cpu.execute()