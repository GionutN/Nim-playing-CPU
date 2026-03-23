	Overview
	This project represents the design and implementation of a small processor that plays Nim.
	The inspiration for this project is the Nimatron, an electromechanical machine exhibited at the 1939–1940 New York World's Fair.
	Obviously, the hardware implementation is completely different, since the Nimatron was not built using transistors; however, the user interface concept is the same.

	Requirements
	Logisim Evolution v3.9.0

	Optional
	Visual Studio 2019
	Python interpreter

	Project Description
	This project includes the following files:
	- The processor circuitry
	- The machine code that executes the game algorithm
	- The algorithm written in pseudo-assembly
	- A C++ source file that allows the game to be played in the command line
	- The CPU understands a restricted instruction set. Therefore, the project also includes a Python script that translates assembly into machine code.

	Architecture Overview
	The main components of the processor are:
	- A 4×7 LED display, where each column represents a heap
	- Four buttons, each corresponding to one heap
	- One main button that marks the end of the player's turn and allows the machine to execute its move
	- ROM memory (16 bits per row) that stores the game algorithm
	- Four 8-bit counter registers corresponding to the heaps (h0, h1, h2, h3)
	- Four 8-bit general-purpose registers (rm, rr, rj, ro)
	- Four 8-bit read-only registers (s2, s1, s1p, rx)
	- Four 1-bit registers acting as input buffers for each heap button (not accessible from code)
	- One 1-bit register that stores whose turn it is (0 = player, 1 = machine)

	Instruction Set Overview
	The instruction set is intentionally minimal and designed specifically to allow the processor to play Nim without unnecessary functionality.
	There are six instruction classes, each 16 bits long.
	Below is the bit layout for each instruction (MSB -> LSB):

	- Load Immediate
	000d ddxx iiii iiii
		d – destination bits
		i – immediate value bits
		x – unused bits

	- Register-to-Register Copy
	001d ddxx rrrr xxxx
		d – destination bits
		r – source bits
		x – unused bits

	- Mathematical Operation
	010x xxxo xxxx xxxx
		o – operation bit
		x – unused bits

	- Jump
	011x xxtt iiii iiii
		t – comparison type
		i – jump address bits
		x – unused bits

	- Kill Clock
	1001 xxxx xxxx xxxx

	- NOP
	101x xxxx xxxx xxxx

	How the Architecture and Instruction Set Work Together
	Some design decisions:
	- Registers h0–h3 are implemented as counters. When the player presses a heap button, the generated impulse acts as a clock signal, and subtraction is performed directly by the counter without executing ROM instructions.
	- Registers h0–h3 and rm, rr, rj, ro are general-purpose and can be used in the main execution instructions.
	- Registers s2, s1, s1p, and rx are read-only because they depend on the values of h0–h3. They can be used as source operands.
	- The processor supports only two mathematical operations: subtraction and XOR.
	- Mathematical operations follow the format: rr = rm * rr, where * is either - or ^.
	- Jumps occur based on conditions evaluated on register rr:
		Always
		rr != 0
		rr <= 0
		rr >= 0
	All comparisons are relative to zero, simplifying hardware implementation.
	- The Kill Clock instruction marks the end of the machine’s turn and allows the player to move. When a heap button is pressed, the generated impulse advances the ROM address by one, ensuring the machine continues execution correctly after the player finishes their move.
	- Code protection mechanisms prevent:
		- Modifying heaps while the machine is executing
		- Ending a turn without removing elements
		- Removing elements from multiple heaps in one turn
	- s2 represents the number of heaps with at least 2 elements
	- s1 represents the number of heaps with exactly one element
	- s1p is s1 modulo 2
	- rx is h0 ^ h1 ^ h2 ^ h3

	Although minimal, the instruction set makes the processor technically programmable for other simple tasks. For example, one could load an immediate value into h0, subtract 5, and output the result to ro.

	Steps to play the game:
	1. enable auto ticking (Simulate -> Auto-Tick Enabled)
	2. (optional) set the ticking frequency to 32Hz or 64 Hz (Simulate -> Auto-Tick Frequency)
	3. stop the simulation (Simulate -> Stop Simulator)
	4. reset the simulation (Simulate -> Reset Simulation)
	5. with the Poke Tool, set the value of turn register to 1 (bottom-left register)
	6. start the simulation (Simulate -> Run simulator continuously)
	7. wait until the machine takes elements from a heap (or until in the ROM, a kill clock (0x9000) instruction is reached)
	8. make your move
	9. press the main button to let the machine run again.
	10. repeat until the one of the LEDs marking the end of the game is on
	11. press any heap button
	12. press the main button
	13. go to step 7 and play again

	Planned Additions
	A Verilog module to make the game playable on real hardware.

	Inspiration
	The hardware design was inspired by the game Turing Complete. (https://store.steampowered.com/app/1444480/Turing_Complete/)