# Chapter 1: Quick Reference Sheet
## Computer System Overview - One-Page Study Guide

---

## 🖥️ BASIC ELEMENTS
| Component | Function | Key Feature |
|-----------|----------|-------------|
| **Processor** | Controls operation, processes data | Contains PC, IR, AC, ALU |
| **Main Memory** | Stores programs & data | **VOLATILE** |
| **I/O Modules** | Connect to external devices | Move data in/out |
| **System Bus** | Communication pathway | Connects all components |

---

## 🔄 INSTRUCTION CYCLE
```
┌─────────────┐
│   FETCH     │ ← PC points to next instruction
│             │   Instruction → IR, PC++
└──────┬──────┘
       ↓
┌─────────────┐
│   EXECUTE   │ ← Perform operation:
│             │   • Processor-Memory
└──────┬──────┘   • Processor-I/O
       ↓           • Data Processing
   (Interrupt?)   • Control
```

---

## ⚡ INTERRUPTS - THE GAME CHANGER

**Why?** Processor is 1,000,000× faster than I/O devices!

**Process:**
1. Device signals interrupt
2. Processor finishes current instruction
3. Save state (PC, PSW)
4. Execute interrupt handler
5. Restore state
6. Resume program

**Types:** Sequential (one at a time) vs Nested (priority-based)

---

## 🏗️ MEMORY HIERARCHY (Fast→Slow, Small→Large, Expensive→Cheap)

```
┌─────────────┐ ← Registers (fastest, smallest)
│   L1 Cache  │
│   L2 Cache  │
│   L3 Cache  │
│ Main Memory │ ← RAM (volatile)
│  Hard Disk  │
│ Optical/Tape│ ← Slowest, largest, cheapest
└─────────────┘
```

**Key Principle:** Locality of Reference
- **Temporal:** Recently used → likely used again soon
- **Spatial:** Nearby items → likely used soon

---

## 💾 CACHE MEMORY

**Formula:** Avg Time = H × T₁ + (1-H) × (T₁ + T₂)
- H = Hit Ratio (% found in cache)
- T₁ = Cache access time
- T₂ = Memory access time

**Example:** H=95%, T₁=2ns, T₂=50ns
→ Avg = 0.95(2) + 0.05(52) = 4.5ns (vs 50ns without cache!)

**How it works:**
1. Check cache first
2. **HIT** → Fast delivery
3. **MISS** → Fetch block from memory, store in cache

---

## 🔄 I/O TECHNIQUES (Worst → Best)

| Technique | How It Works | Efficiency |
|-----------|--------------|------------|
| **Programmed I/O** | Processor polls status repeatedly | ⭐ Poor |
| **Interrupt-Driven** | I/O interrupts when ready | ⭐⭐ Better |
| **DMA** | Direct memory↔I/O transfer | ⭐⭐⭐ Best |

**DMA Wins!** Processor only involved at start & end

---

## 🔢 PROCESSOR TYPES

| Type | Purpose | Example Use |
|------|---------|-------------|
| **CPU** | General computing | Everything |
| **GPU** | SIMD array processing | Graphics, ML, physics |
| **DSP** | Signal processing | Audio/video codecs |
| **SoC** | All-in-one chip | Smartphones, tablets |

---

## 👥 MULTIPROCESSING

### **SMP (Symmetric Multiprocessor)**
- Multiple similar processors
- Share memory & I/O
- All can do same functions
- **Challenge:** Cache coherence

### **Multicore (Chip Multiprocessor)**
- Multiple cores on one chip
- Each core: own L1/L2 cache
- Shared L3 cache
- **Example:** Intel Core i7 (4 cores)

**Benefits:** Performance, Availability, Scalability

---

## 📊 KEY REGISTERS

| Register | Holds | Purpose |
|----------|-------|---------|
| **PC** | Next instruction address | Fetch control |
| **IR** | Current instruction | Decode & execute |
| **AC** | Data/results | Arithmetic ops |
| **MAR** | Memory address | Memory access |
| **MBR** | Memory data | Data transfer |

---

## 🎯 CRITICAL CONCEPTS

1. **Volatile vs Non-volatile**
   - Volatile: RAM, cache (loses data)
   - Non-volatile: Disk, flash (keeps data)

2. **Memory Access Pattern**
   - Processor → Cache → Main Memory → Disk
   - Each level backs up the one above

3. **Interrupt Priority**
   - Higher priority can interrupt lower
   - Example: Network > Disk > Printer

4. **Locality Exploitation**
   - Loops → Temporal locality
   - Arrays → Spatial locality
   - Cache works because of this!

---

## 💡 EXAM TIPS

✅ **Know cold:**
- Instruction cycle (fetch-execute)
- Interrupt handling steps
- Cache hit ratio formula
- I/O technique comparison
- SMP characteristics

✅ **Be able to:**
- Calculate average memory access time
- Trace instruction execution
- Explain why interrupts improve performance
- Draw system architecture diagram

✅ **Common mistakes:**
- Confusing PC (address) with IR (instruction)
- Thinking cache is OS-managed (it's hardware!)
- Forgetting volatile = loses data when off
- Mixing up memory hierarchy order

---

## 🔑 VOCABULARY SPEED ROUND

- **Volatile:** Loses data when power off
- **Hit Ratio:** % of cache hits
- **Locality:** Memory access clustering
- **DMA:** Direct Memory Access
- **SMP:** Symmetric Multiprocessor
- **SoC:** System on a Chip
- **SIMD:** Single Instruction Multiple Data
- **PSW:** Program Status Word
- **Multicore:** Multiple CPUs on one chip

---

## 📈 PERFORMANCE HIERARCHY

**Fastest → Slowest:**
Registers > L1 > L2 > L3 > RAM > SSD > HDD > Optical

**Most Expensive → Cheapest (per bit):**
Registers > Cache > RAM > SSD > HDD > Tape

**Remember:** You can't have fast, large, AND cheap!

---

## ⚠️ DON'T CONFUSE!

| This | With This |
|------|-----------|
| PC (Program Counter) | IR (Instruction Register) |
| Cache (hardware) | Virtual memory (OS) |
| Multicore (one chip) | SMP (multiple chips) |
| Interrupt (normal) | Exception (error) |
| Volatile (RAM) | Non-volatile (disk) |

---

**Print this sheet and keep it handy while studying! 📚**
