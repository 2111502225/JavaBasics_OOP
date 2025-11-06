# Chapter 1: Practice Quiz with Answers
## Quick Self-Assessment

---

## PRACTICE QUIZ (30 Questions)

### Section 1: Basic Concepts (1-10)

**1. What does an Operating System manage?**
   - A) Only the processor
   - B) Hardware resources, secondary memory, and I/O devices
   - C) Only application software
   - D) Network connections only

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: An OS exploits hardware resources of processors and manages secondary memory and I/O devices on behalf of users.
</details>

---

**2. Which component is volatile?**
   - A) Hard disk
   - B) Main memory (RAM)
   - C) SSD
   - D) ROM

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: Main memory is volatile - it loses its contents when the computer is shut down.
</details>

---

**3. What does the Program Counter (PC) contain?**
   - A) The current instruction
   - B) The address of the next instruction to be fetched
   - C) The number of instructions executed
   - D) The processor speed

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: The PC holds the address of the next instruction to be fetched from memory.
</details>

---

**4. Which is NOT a stage in the basic instruction cycle?**
   - A) Fetch
   - B) Execute
   - C) Compile
   - D) Interrupt check

<details>
<summary>Click for Answer</summary>
**Answer: C**
Explanation: The instruction cycle consists of Fetch, Execute, and Interrupt check. Compilation happens before execution.
</details>

---

**5. What type of processor uses SIMD techniques?**
   - A) CPU only
   - B) GPU
   - C) Hard disk controller
   - D) Network card

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: GPUs use Single-Instruction Multiple Data (SIMD) for efficient array processing.
</details>

---

**6. DSP stands for:**
   - A) Data Storage Processor
   - B) Digital Signal Processor
   - C) Direct System Processing
   - D) Dynamic Speed Processing

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: DSP = Digital Signal Processor, used for audio/video signal processing.
</details>

---

**7. A System on a Chip (SoC) is primarily designed for:**
   - A) Desktop computers
   - B) Supercomputers
   - C) Handheld devices
   - D) Server farms

<details>
<summary>Click for Answer</summary>
**Answer: C**
Explanation: SoCs integrate CPUs, GPUs, DSPs, and memory on one chip for handheld devices.
</details>

---

**8. The system bus connects:**
   - A) Only the processor and memory
   - B) Processors, main memory, and I/O modules
   - C) Only I/O devices
   - D) External devices only

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: The system bus provides communication among all major components.
</details>

---

**9. Which register holds the instruction currently being executed?**
   - A) Program Counter (PC)
   - B) Instruction Register (IR)
   - C) Memory Address Register (MAR)
   - D) Accumulator (AC)

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: The IR holds the current instruction after it's fetched from memory.
</details>

---

**10. What happens to the PC after each instruction fetch?**
   - A) It's reset to zero
   - B) It's incremented to point to the next instruction
   - C) It's decremented
   - D) It remains unchanged

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: The PC is incremented after each fetch to point to the next sequential instruction.
</details>

---

### Section 2: Interrupts (11-15)

**11. The primary purpose of interrupts is to:**
   - A) Stop the processor
   - B) Improve processor utilization
   - C) Increase memory size
   - D) Speed up the clock

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: Interrupts prevent the processor from idly waiting for slow I/O devices.
</details>

---

**12. When an interrupt occurs, what must be saved?**
   - A) Only the Program Counter
   - B) The entire memory
   - C) PC and Program Status Word (PSW)
   - D) All registers permanently

<details>
<summary>Click for Answer</summary>
**Answer: C**
Explanation: At minimum, PC and PSW must be saved to resume the interrupted program.
</details>

---

**13. In nested interrupt processing:**
   - A) All interrupts are disabled
   - B) Higher priority interrupts can interrupt lower priority handlers
   - C) Only one interrupt can occur
   - D) Interrupts are processed sequentially only

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: Nested processing allows higher-priority interrupts to preempt lower-priority handlers.
</details>

---

**14. Which is typically the HIGHEST priority interrupt?**
   - A) Printer
   - B) Keyboard
   - C) Network/Communications
   - D) Mouse

<details>
<summary>Click for Answer</summary>
**Answer: C**
Explanation: Time-critical devices like network typically have highest priority.
</details>

---

**15. After handling an interrupt, the processor:**
   - A) Restarts from the beginning
   - B) Resumes the interrupted program at the point of interruption
   - C) Shuts down
   - D) Clears all memory

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: The saved state allows resumption at exactly where the program was interrupted.
</details>

---

### Section 3: Memory Hierarchy (16-20)

**16. In the memory hierarchy, which is FASTEST?**
   - A) Hard disk
   - B) Main memory
   - C) L1 Cache
   - D) L3 Cache

<details>
<summary>Click for Answer</summary>
**Answer: C**
Explanation: L1 cache is closest to the processor and fastest.
</details>

---

**17. The principle of locality of reference includes:**
   - A) Only temporal locality
   - B) Only spatial locality
   - C) Both temporal and spatial locality
   - D) Neither temporal nor spatial locality

<details>
<summary>Click for Answer</summary>
**Answer: C**
Explanation: Locality includes both temporal (time-based) and spatial (location-based) clustering.
</details>

---

**18. Going DOWN the memory hierarchy:**
   - A) Cost per bit increases
   - B) Access time decreases
   - C) Capacity increases
   - D) Speed increases

<details>
<summary>Click for Answer</summary>
**Answer: C**
Explanation: Lower levels have larger capacity but are slower and cheaper per bit.
</details>

---

**19. Cache memory is:**
   - A) Managed by the operating system
   - B) Managed by hardware and invisible to OS
   - C) Slower than main memory
   - D) Larger than main memory

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: Cache is hardware-managed and transparent to the OS.
</details>

---

**20. A cache "hit" means:**
   - A) The cache is full
   - B) The requested data is found in cache
   - C) The cache needs to be cleared
   - D) An error occurred

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: A hit means the data was found in cache, allowing fast access.
</details>

---

### Section 4: I/O Techniques (21-25)

**21. In programmed I/O, the processor:**
   - A) Uses interrupts
   - B) Repeatedly polls the I/O device status
   - C) Uses DMA
   - D) Sleeps until I/O completes

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: Programmed I/O requires the processor to repeatedly check status (polling).
</details>

---

**22. Which I/O technique is MOST efficient?**
   - A) Programmed I/O
   - B) Interrupt-driven I/O
   - C) Direct Memory Access (DMA)
   - D) All are equally efficient

<details>
<summary>Click for Answer</summary>
**Answer: C**
Explanation: DMA transfers data directly without processor involvement for each byte.
</details>

---

**23. In DMA, the processor is involved:**
   - A) In every data transfer
   - B) Only at the beginning and end
   - C) Never
   - D) Only when errors occur

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: DMA only requires processor to initiate and receive completion notification.
</details>

---

**24. The main drawback of programmed I/O is:**
   - A) It's too complex
   - B) The processor wastes time waiting
   - C) It requires special hardware
   - D) It's too expensive

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: The processor is tied up polling, severely degrading performance.
</details>

---

**25. DMA competes with the processor for:**
   - A) Cache memory
   - B) Registers
   - C) System bus access
   - D) Power supply

<details>
<summary>Click for Answer</summary>
**Answer: C**
Explanation: DMA needs bus access to transfer data, which may cause processor to pause briefly.
</details>

---

### Section 5: Multiprocessing (26-30)

**26. In an SMP system, all processors:**
   - A) Must be different types
   - B) Can perform the same functions
   - C) Have separate memory
   - D) Cannot share I/O devices

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: "Symmetric" means all processors can perform the same functions.
</details>

---

**27. The cache coherence problem occurs in:**
   - A) Single processor systems
   - B) Systems with multiple caches
   - C) Systems without cache
   - D) Only in GPUs

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: Multiple caches may have different values for the same memory location.
</details>

---

**28. A multicore processor has:**
   - A) Multiple processors on separate chips
   - B) Multiple cores on a single chip
   - C) Only one core
   - D) No cache memory

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: Multicore = multiple processor cores on one piece of silicon (die).
</details>

---

**29. Each core in a multicore processor typically has:**
   - A) No cache
   - B) Only shared cache
   - C) Its own L1 cache
   - D) No registers

<details>
<summary>Click for Answer</summary>
**Answer: C**
Explanation: Each core has its own L1 (and usually L2) cache, with shared L3.
</details>

---

**30. An advantage of SMP is:**
   - A) Lower cost only
   - B) Improved availability - system continues if one processor fails
   - C) Simpler programming
   - D) No need for an operating system

<details>
<summary>Click for Answer</summary>
**Answer: B**
Explanation: SMP provides fault tolerance - failure of one processor doesn't halt the system.
</details>

---

## CALCULATION PRACTICE

### Problem 1: Cache Performance

**Given:**
- L1 Cache access time: 5 ns
- Main Memory access time: 100 ns
- Hit ratio: 92%

**Calculate the average memory access time.**

<details>
<summary>Click for Answer</summary>

**Solution:**
```
Average Time = H × T₁ + (1-H) × (T₁ + T₂)
             = 0.92 × 5 + 0.08 × (5 + 100)
             = 4.6 + 0.08 × 105
             = 4.6 + 8.4
             = 13 ns
```

**Answer: 13 nanoseconds**

Without cache, every access would take 100 ns. With 92% hit ratio, average is only 13 ns - that's 7.7× faster!
</details>

---

### Problem 2: Memory Hierarchy

**Arrange these in order from FASTEST to SLOWEST:**
- Hard Disk Drive
- L2 Cache
- Registers
- Main Memory (RAM)
- L1 Cache

<details>
<summary>Click for Answer</summary>

**Answer (Fastest → Slowest):**
1. Registers
2. L1 Cache
3. L2 Cache
4. Main Memory (RAM)
5. Hard Disk Drive

**Remember:** Closer to processor = faster but smaller and more expensive
</details>

---

### Problem 3: Instruction Execution

**How many memory accesses are needed to execute this instruction?**
```
LOAD AC, [500]  ; Load value from memory address 500 into accumulator
```

<details>
<summary>Click for Answer</summary>

**Answer: 2 memory accesses**

1. **Fetch**: Read the instruction itself from memory
2. **Execute**: Read the data from address 500

If it were a STORE instruction, the execute phase would write instead of read, but still 2 total accesses.
</details>

---

## SCORE YOURSELF

- **27-30 correct**: Excellent! You've mastered the material 🌟
- **23-26 correct**: Very good! Review the topics you missed 👍
- **19-22 correct**: Good foundation, but study more 📚
- **15-18 correct**: Need more review - focus on weak areas 📖
- **Below 15**: Significant review needed - reread the chapter 🔄

---

## STUDY RECOMMENDATIONS BASED ON WEAK AREAS

**If you struggled with Questions 1-10 (Basic Concepts):**
- Review the four basic computer elements
- Study the instruction cycle diagram
- Memorize what each register does (PC, IR, AC, MAR, MBR)

**If you struggled with Questions 11-15 (Interrupts):**
- Understand WHY interrupts exist (processor utilization)
- Practice drawing the interrupt handling flowchart
- Compare sequential vs nested interrupt processing

**If you struggled with Questions 16-20 (Memory):**
- Memorize the memory hierarchy order
- Understand locality of reference with examples
- Practice cache hit ratio calculations

**If you struggled with Questions 21-25 (I/O):**
- Create a comparison table of the three I/O techniques
- Understand the trade-offs of each method
- Focus on why DMA is most efficient

**If you struggled with Questions 26-30 (Multiprocessing):**
- Understand the difference between SMP and multicore
- Learn the characteristics that define an SMP
- Study the cache coherence problem

---

## NEXT STEPS

1. ✅ Review any questions you got wrong
2. ✅ Read the detailed explanations
3. ✅ Study the summary document for those topics
4. ✅ Try the practice problems again tomorrow
5. ✅ Take the full test when you're ready

**Good luck with your studies! 🎓**
