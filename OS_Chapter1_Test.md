# Chapter 1: Computer System Overview - TEST
## Operating Systems: Internals and Design Principles

**Name:** _________________ **Date:** _________________

**Instructions:** Answer all questions. Show your work for calculations.

---

## PART A: Multiple Choice (2 points each)

1. **Which of the following is NOT a basic element of a computer system?**
   - A) Processor
   - B) Main Memory
   - C) Compiler
   - D) System Bus

2. **Main memory is characterized as:**
   - A) Non-volatile and permanent
   - B) Volatile and loses contents when powered off
   - C) Slower than secondary storage
   - D) Managed entirely by hardware

3. **The Program Counter (PC) holds:**
   - A) The current instruction being executed
   - B) The address of the next instruction to be fetched
   - C) The result of the last arithmetic operation
   - D) The number of instructions executed

4. **Which processor type uses SIMD (Single-Instruction Multiple Data) techniques?**
   - A) CPU
   - B) GPU
   - C) DSP
   - D) DMA Controller

5. **The primary purpose of interrupts is to:**
   - A) Stop program execution when errors occur
   - B) Improve processor utilization by avoiding idle waiting
   - C) Increase memory capacity
   - D) Speed up the system bus

6. **In the memory hierarchy, as you go from top to bottom:**
   - A) Cost per bit increases
   - B) Access time decreases
   - C) Capacity increases
   - D) Frequency of access increases

7. **Cache memory is:**
   - A) Visible to and managed by the operating system
   - B) Slower than main memory but larger
   - C) Invisible to the OS and managed by hardware
   - D) A type of secondary storage

8. **The principle of locality of reference states that:**
   - A) All memory locations are equally likely to be accessed
   - B) Memory references tend to cluster in time and space
   - C) Cache memory must be located near the processor
   - D) I/O devices should be close to main memory

9. **Which I/O technique is MOST efficient for large data transfers?**
   - A) Programmed I/O
   - B) Interrupt-driven I/O
   - C) Direct Memory Access (DMA)
   - D) Polling

10. **In a Symmetric Multiprocessor (SMP) system:**
    - A) One processor controls all others
    - B) All processors can perform the same functions
    - C) Processors cannot share memory
    - D) Only one processor can access I/O at a time

11. **A multicore processor is also known as:**
    - A) System on a Chip (SoC)
    - B) Chip multiprocessor
    - C) Symmetric multiprocessor
    - D) Digital Signal Processor

12. **During the FETCH stage of the instruction cycle:**
    - A) The instruction is executed
    - B) Data is written to memory
    - C) The instruction is loaded from memory into the IR
    - D) Interrupts are processed

13. **Which register contains the instruction currently being executed?**
    - A) Program Counter (PC)
    - B) Instruction Register (IR)
    - C) Memory Address Register (MAR)
    - D) Accumulator (AC)

14. **The cache coherence problem occurs when:**
    - A) Cache is full and needs to be cleared
    - B) Multiple caches may contain different values for the same memory location
    - C) Cache access time is too slow
    - D) The processor cannot find data in cache

15. **A System on a Chip (SoC) is designed primarily for:**
    - A) Supercomputers
    - B) Handheld devices
    - C) Server farms
    - D) Desktop workstations

---

## PART B: True/False (1 point each)

16. **T / F** - The Instruction Register (IR) holds the address of the next instruction to be fetched.

17. **T / F** - Volatile memory retains its contents when the computer is shut down.

18. **T / F** - GPUs are now used for general numerical processing, not just graphics rendering.

19. **T / F** - In programmed I/O, the processor must repeatedly check the status of the I/O module.

20. **T / F** - Cache memory is larger but slower than main memory.

21. **T / F** - The system bus provides communication among processors, main memory, and I/O modules.

22. **T / F** - In nested interrupt processing, a higher-priority interrupt can interrupt a lower-priority interrupt handler.

23. **T / F** - DMA requires the processor to be involved in every data transfer between memory and I/O.

24. **T / F** - Each core in a multicore processor typically has its own L1 cache.

25. **T / F** - Secondary memory is also called auxiliary memory or external memory.

---

## PART C: Fill in the Blanks (2 points each)

26. The four types of actions performed during instruction execution are: Processor-Memory, Processor-I/O, Data Processing, and _____________.

27. The _____________ is a principle that states memory references by the processor tend to cluster.

28. In a two-level memory system, the _____________ is the fraction of all memory accesses found in the faster memory.

29. A _____________ is a separate module that can transfer entire blocks of data directly between memory and I/O without processor involvement.

30. The three levels of cache memory are _____________, L2, and L3.

31. _____________ memory is also referred to as real memory or primary memory.

32. The _____________ contains the address of the next instruction to be fetched.

33. DSP stands for _____________ _____________ Processor.

34. In an SMP system, the problem of keeping multiple caches consistent is called the _____________ _____________ problem.

35. A _____________ consists of multiple processors (cores) on a single piece of silicon (die).

---

## PART D: Short Answer (5 points each)

36. **Explain the basic instruction cycle.** Describe the two main stages and what happens in each.

37. **Why are interrupts important?** Explain how they improve system performance compared to programmed I/O.

38. **Describe the memory hierarchy.** List at least four levels from fastest to slowest and explain the trade-offs involved.

39. **Compare and contrast the three I/O techniques:** Programmed I/O, Interrupt-driven I/O, and Direct Memory Access (DMA).

40. **What is a Symmetric Multiprocessor (SMP)?** List at least three characteristics that define an SMP system.

---

## PART E: Problem Solving (10 points each)

### Problem 41: Cache Performance Calculation

A computer system has a two-level memory hierarchy:
- **L1 Cache:** Access time = 2 nanoseconds (ns)
- **Main Memory:** Access time = 50 ns

**Questions:**
a) If the hit ratio is 90% (H = 0.90), calculate the average memory access time.

b) If the hit ratio is 98% (H = 0.98), calculate the average memory access time.

c) Explain why even a small increase in hit ratio makes a significant difference in performance.

**Show your work:**

---

### Problem 42: Interrupt Processing Scenario

Consider a system with three types of interrupts with the following priorities (1 = lowest, 5 = highest):
- **Printer:** Priority 2
- **Disk:** Priority 4  
- **Network:** Priority 5

**Scenario:** The processor is executing a user program when the following events occur in this order:
1. At time T=0: Printer interrupt occurs
2. At time T=5: Disk interrupt occurs (while handling printer interrupt)
3. At time T=8: Network interrupt occurs (while handling disk interrupt)

**Questions:**
a) If the system uses **sequential interrupt processing** (interrupts disabled during handling), in what order will the interrupts be handled?

b) If the system uses **nested interrupt processing** (higher priority can interrupt lower priority), describe the sequence of events and which interrupt handlers will be interrupted.

c) Which approach (sequential or nested) is more efficient for time-critical operations? Explain why.

---

### Problem 43: Instruction Execution Trace

Given a hypothetical processor with the following characteristics:
- 16-bit instructions and data
- 4-bit opcode, 12-bit address
- Single accumulator (AC)
- Opcodes: 1=LOAD, 2=STORE, 5=ADD

**Memory contents:**
- Address 300: 1940 (LOAD from address 940)
- Address 301: 5941 (ADD from address 941)
- Address 302: 2942 (STORE to address 942)
- Address 940: 0005
- Address 941: 0003
- Address 942: 0000

**Questions:**
a) Trace the execution of these three instructions. For each instruction, show:
   - PC value before fetch
   - Instruction fetched
   - PC value after fetch
   - Operation performed
   - AC value after execution

b) What is the final value stored at address 942?

c) How many memory accesses (reads or writes) were performed in total?

---

## PART F: Essay Questions (15 points each)

### Question 44: Memory Hierarchy and Locality

Write a detailed essay explaining:
- Why a memory hierarchy is necessary in modern computer systems
- The principle of locality of reference and its two types
- How cache memory exploits locality to improve performance
- The trade-offs between different levels of the memory hierarchy

Your essay should be 300-400 words and include specific examples.

---

### Question 45: Evolution of Processor Architecture

Write an essay discussing:
- The evolution from single-core microprocessors to multicore processors
- The differences between multiprocessor and multicore systems
- The role of specialized processors (GPUs, DSPs) in modern computing
- The concept of System on a Chip (SoC) and its advantages for mobile devices

Your essay should be 300-400 words and explain why these architectural changes occurred.

---

## PART G: Diagram/Illustration (10 points each)

### Question 46: Draw and Label

Draw a detailed diagram showing:
- The basic elements of a computer system (Processor, Main Memory, I/O Modules, System Bus)
- Inside the processor, show: PC, IR, AC, MAR, MBR
- Show the flow of data and control signals between components
- Label all components clearly

---

### Question 47: Interrupt Handling Flow

Create a flowchart or sequence diagram showing:
- The complete process of interrupt handling from the moment an interrupt signal is received
- Include: interrupt detection, saving state, executing interrupt handler, restoring state, resuming program
- Show the role of PC, PSW, and the interrupt handler

---

## BONUS QUESTION (10 points)

### Question 48: Real-World Application

Research your own computer (laptop, desktop, or smartphone) and answer:
- How many processor cores does it have?
- What are the sizes of L1, L2, and L3 caches?
- Does it have a GPU? If so, what type?
- How much main memory (RAM) does it have?
- Explain how the concepts from this chapter (instruction execution, cache, interrupts, multicore) apply to your device's operation.

Provide specific technical specifications and explain how they relate to the chapter concepts.

---

## ANSWER KEY SECTION
## (For Instructor Use Only)

### PART A: Multiple Choice Answers
1. C  2. B  3. B  4. B  5. B  6. C  7. C  8. B  9. C  10. B  11. B  12. C  13. B  14. B  15. B

### PART B: True/False Answers
16. F (PC holds next instruction address, not IR)
17. F (Volatile memory LOSES contents when powered off)
18. T
19. T
20. F (Cache is smaller and faster than main memory)
21. T
22. T
23. F (DMA only involves processor at beginning and end)
24. T
25. T

### PART C: Fill in the Blanks Answers
26. Control
27. Locality of Reference (or Principle of Locality)
28. Hit Ratio
29. DMA module (or DMA controller)
30. L1
31. Main
32. Program Counter (PC)
33. Digital Signal
34. Cache Coherence
35. Multicore processor (or Chip multiprocessor)

### PART E: Problem Solutions

**Problem 41:**
a) Average time = 0.90 × 2 + 0.10 × (2 + 50) = 1.8 + 5.2 = 7.0 ns
b) Average time = 0.98 × 2 + 0.02 × (2 + 50) = 1.96 + 1.04 = 3.0 ns
c) Increasing hit ratio from 90% to 98% (8% increase) reduces average access time from 7.0 ns to 3.0 ns (57% improvement), showing that cache performance is highly sensitive to hit ratio.

**Problem 42:**
a) Sequential: Printer → Disk → Network (in order of occurrence)
b) Nested: Start Printer handler → Disk interrupts (higher priority) → Network interrupts Disk handler (highest priority) → Resume Disk handler → Resume Printer handler → Resume user program
c) Nested is more efficient for time-critical operations because high-priority interrupts (like network) are handled immediately rather than waiting for lower-priority handlers to complete.

**Problem 43:**
a) 
- Instruction 1: PC=300, Fetch 1940, PC=301, LOAD from 940, AC=0005
- Instruction 2: PC=301, Fetch 5941, PC=302, ADD from 941, AC=0008
- Instruction 3: PC=302, Fetch 2942, PC=303, STORE to 942, AC=0008
b) Final value at 942: 0008
c) Total memory accesses: 6 (3 instruction fetches + 2 data reads + 1 data write)

---

**Total Points: 200**

**Grading Scale:**
- A: 180-200 (90-100%)
- B: 160-179 (80-89%)
- C: 140-159 (70-79%)
- D: 120-139 (60-69%)
- F: Below 120 (<60%)

---

**Time Limit:** 120 minutes (2 hours)

**Good Luck! 🎓**
