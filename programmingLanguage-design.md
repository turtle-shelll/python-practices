# Programming Language Learning Blueprint

**Purpose:** a language-independent set of questions to ask (and tiny experiments to run) whenever you start learning a new programming language. Every language is built from the same ~25 building blocks. Languages differ in *which choice they made* for each block. If you can answer the questions in this file, you understand the language's "personality" in days instead of months.

**How to use it**
1. Pick the new language. Create a copy of the [fill-in template](#26-fill-in-template-for-a-new-language) at the end.
2. Go section by section. For each question, find the answer in the official docs **and prove it with a 3-5 line experiment** (a REPL, playground or scratch file).
3. Write what surprised you. Surprises are the language's unique concepts (Promises in JavaScript, dunder methods in Python, ownership in Rust, goroutines in Go...).

> Languages used in the examples: **JavaScript (JS), TypeScript (TS), Python, Java, C#, C, C++, Go, Rust, Kotlin, Swift, PHP, Ruby**. Details can change between versions, so always verify against the version you install.

---

## Table of contents
1. [The 5 big design axes (read this first)](#1-the-5-big-design-axes-read-this-first)
2. [Execution model: how does the code run?](#2-execution-model-how-does-the-code-run)
3. [Syntax basics](#3-syntax-basics)
4. [Variables: declaration, mutability, constants](#4-variables-declaration-mutability-constants)
5. [Types and type systems](#5-types-and-type-systems)
6. [Memory: how each value is stored and behaves](#6-memory-how-each-value-is-stored-and-behaves)
7. [Scope and lifetime](#7-scope-and-lifetime)
8. [Type conversion and casting](#8-type-conversion-and-casting)
9. [Comparison and equality (per data type)](#9-comparison-and-equality-per-data-type)
10. [Operators](#10-operators)
11. [Conditionals: if / else / switch / match](#11-conditionals-if--else--switch--match)
12. [Loops: how many kinds and how they behave](#12-loops-how-many-kinds-and-how-they-behave)
13. [Functions](#13-functions)
14. [Built-in data structures](#14-built-in-data-structures)
15. [Strings and text](#15-strings-and-text)
16. [Objects and OOP](#16-objects-and-oop)
17. [Access control: public, private, protected](#17-access-control-public-private-protected)
18. [Error handling](#18-error-handling)
19. [Concurrency and asynchronous programming](#19-concurrency-and-asynchronous-programming)
20. [Modules, packages and dependencies](#20-modules-packages-and-dependencies)
21. [Language-unique concepts ("what is special here?")](#21-language-unique-concepts-what-is-special-here)
22. [Standard library and I/O](#22-standard-library-and-io)
23. [Tooling and ecosystem](#23-tooling-and-ecosystem)
24. [Gotchas, performance and security model](#24-gotchas-performance-and-security-model)
25. [Experiments to run in your first week](#25-experiments-to-run-in-your-first-week)
26. [Fill-in template for a new language](#26-fill-in-template-for-a-new-language)
27. [Master checklist (copy/paste)](#27-master-checklist-copypaste)

---

## 1. The 5 big design axes (read this first)

Almost every behavior you meet is a consequence of choices on these axes. Place your new language on each one.

| Axis | Question | Typical choices |
|---|---|---|
| **Execution** | Is code compiled ahead of time, interpreted, or run on a VM / JIT? | Compiled to machine code (C, C++, Go, Rust, Swift); bytecode on a VM (Java, C#, Kotlin, Python); interpreted/JIT (JS, Ruby, PHP) |
| **Typing time** | Are types checked before running (static) or while running (dynamic)? | Static: Java, C#, C, C++, Go, Rust, Kotlin, Swift, TS. Dynamic: Python, JS, Ruby, PHP |
| **Typing strength** | Does the language silently convert between types? | Strong/strict: Python, Rust, Go, Java (mostly). Weak/coercing: JS, PHP, C (implicit conversions) |
| **Memory management** | Who frees memory? | Manual (C), RAII/ownership (C++, Rust), garbage collector (Java, C#, Go, JS, Python, Kotlin), reference counting (Swift, Python partly) |
| **Paradigm** | Objects? Functions? Both? | OOP-first (Java, C#), multi-paradigm (Python, JS, Kotlin, Swift, Rust, Go), procedural (C) |

Two related questions:
- **Value semantics or reference semantics** by default? (assigning `b = a` copies the data, or makes both names point to the same data?)
- **Mutable by default or immutable by default?** (Rust and Swift lean immutable; most others lean mutable.)

---

## 2. Execution model: how does the code run?

**Questions**
- [ ] Is there a compiler, an interpreter, a VM, or a JIT? What does each produce (machine code, bytecode, nothing)?
- [ ] What is the **entry point**? (`main()` function, top-level script, module `__main__`, `index.js`, a class with `public static void main`.)
- [ ] How do I run one file? How do I run a project? Is there a REPL / playground?
- [ ] What does a "build" produce (binary, JAR, wheel, bundle, `.pyc`)? Is the output portable across OS/CPU?
- [ ] Are errors found at **compile time**, **startup time** or **runtime**?
- [ ] Is there a runtime that must be installed on the target machine (JVM, .NET runtime, Node, Python) or is it a self-contained binary (Go, Rust, C)?
- [ ] Is execution single-threaded by default? Is there a global lock (Python's GIL) or an event loop (JS)?

| Language | Typical model | Entry point | Quick run |
|---|---|---|---|
| JavaScript | JIT (V8 etc.) | top of file / `index.js` | `node file.js` |
| TypeScript | Compiled to JS (or run via tools) | same as JS | `tsc` then `node`, or a runner |
| Python | Bytecode + interpreter VM (CPython) | top of script; `if __name__ == "__main__":` idiom | `python file.py` |
| Java | Bytecode on JVM (JIT) | `public static void main(String[] args)` | `javac` + `java`, or `java File.java` |
| C# | IL on .NET runtime (JIT/AOT) | `Main` / top-level statements | `dotnet run` |
| C / C++ | Ahead-of-time to machine code | `int main()` | `gcc file.c && ./a.out` |
| Go | AOT to a static binary | `func main()` in `package main` | `go run .` |
| Rust | AOT to a binary | `fn main()` | `cargo run` |
| Kotlin | JVM bytecode (also native/JS) | `fun main()` | `kotlinc`/Gradle |
| Swift | AOT (LLVM) | top-level / `@main` | `swift run` |
| PHP | Interpreted with opcode cache | top of script, request-driven | `php file.php` |
| Ruby | Interpreted VM | top of script | `ruby file.rb` |

---

## 3. Syntax basics

**Questions**
- [ ] How are **statements** ended? (`;` required, optional, or newline.) Python/Go/Kotlin/Swift: newline; JS: `;` optional but ASI (automatic semicolon insertion) has traps; C/Java/C#: required.
- [ ] How are **blocks** defined? Braces `{}` (C family, JS, Java, Go, Rust), indentation (Python), `end` keyword (Ruby).
- [ ] Is whitespace significant? (Python: yes. Most others: no.)
- [ ] How do I write **comments**? (`//`, `/* */`, `#`, `--`, doc comments.)
- [ ] What are the **naming conventions** (camelCase, snake_case, PascalCase, UPPER_SNAKE for constants)? Are they enforced by the compiler (Go: capitalization = exported) or just convention?
- [ ] Is the language **case-sensitive**? (Almost all are; some old ones are not.)
- [ ] What are the **reserved keywords**? Are there contextual keywords?
- [ ] What does a **"Hello, World"** with a function and a variable look like?
- [ ] How do I print/log? How do I read input?
- [ ] Are expressions and statements distinct? (In Rust/Kotlin/Ruby many constructs like `if` are expressions that return values.)

---

## 4. Variables: declaration, mutability, constants

A variable is a **name** bound to a **value** (or to a memory location). Ask: *what exactly does the keyword guarantee?*

### 4.1 Questions
- [ ] How do I **declare** a variable? Is a declaration separate from initialization?
- [ ] Do I have to write the **type**, or is it **inferred**?
- [ ] What is the value of a variable that is declared but **not initialized**? (error, `undefined`, `null`, zero value, garbage memory?)
- [ ] Can the variable be **re-assigned**? Can the **value itself** be changed (mutated)? *(These are two different things.)*
- [ ] How do I declare a **constant**? Compile-time or run-time constant?
- [ ] Can I **redeclare** the same name in the same scope? **Shadow** it in an inner scope?
- [ ] Can I declare multiple variables at once? Swap values? Destructure/unpack?
- [ ] How do I get/print the **type** of a variable at runtime?
- [ ] Is there a **default (zero) value** per type?
- [ ] What happens to a name that is never used (warning? error?)

### 4.2 Declaration keywords across languages

| Language | Mutable variable | Immutable / constant | Notes |
|---|---|---|---|
| **JavaScript** | `let x = 1` (block scope), `var x = 1` (function scope, hoisted, legacy) | `const x = 1` | `const` forbids **re-assignment**, not mutation: `const a=[]; a.push(1)` works. `var` is initialized to `undefined` before its line runs (hoisting). `let/const` have a "temporal dead zone". |
| **TypeScript** | `let x: number = 1` | `const`, `readonly` (properties), `as const` | Types are erased at runtime. |
| **Python** | `x = 1` (no keyword) | convention `MAX_SIZE = 10`; `typing.Final` is a hint only | Assignment *binds a name* to an object. No declaration step. `global`/`nonlocal` change which scope a name lives in. |
| **Java** | `int x = 1;` | `final int x = 1;` | `final` blocks re-assignment; a `final` object can still change internally. `var x = 1;` (Java 10+) infers a local type. Fields get default values; locals must be initialized. |
| **C#** | `int x = 1;` `var x = 1;` | `const int X = 1;` (compile-time), `readonly` field (set in constructor) | `var` is static type inference, not dynamic. |
| **C** | `int x = 1;` | `const int x = 1;`, `#define X 1` (preprocessor text replacement) | Uninitialized locals contain **indeterminate garbage**. |
| **C++** | `int x = 1;` `auto x = 1;` | `const`, `constexpr` (compile-time) | References (`int&`) alias other variables. |
| **Go** | `var x int = 1`, `x := 1` (short form, inside functions only) | `const x = 1` | Every type has a **zero value** (0, "", false, nil); declared-but-unused local variables are a compile error. |
| **Rust** | `let mut x = 1;` | `let x = 1;` (immutable by default), `const X: i32 = 1;`, `static` | Shadowing (`let x = x + 1;`) is allowed and common. Variables must be initialized before use. |
| **Kotlin** | `var x = 1` | `val x = 1`, `const val` (compile-time) | `val` = read-only reference. `lateinit` for deferred init. |
| **Swift** | `var x = 1` | `let x = 1` | Prefer `let`; compiler warns on never-mutated `var`. |
| **PHP** | `$x = 1;` | `const X = 1;`, `define('X', 1)` | Variables start with `$`. |
| **Ruby** | `x = 1` | `CONSTANT = 1` (re-assigning warns, not forbidden) | Sigils: `@x` instance, `@@x` class, `$x` global. `freeze` makes objects immutable. |

### 4.3 "const / final / val / let" - four different meanings
Ask: **what is frozen?**
1. **The binding only** (JS `const`, Java `final`, Kotlin `val`): you can't point the name elsewhere, but the object can change.
2. **The value deeply** (Rust `let` without `mut`, Swift `let` with value types, C++ `const` objects): the compiler forbids modification through that name.
3. **Compile-time constant** (C# `const`, Kotlin `const val`, C++ `constexpr`, Rust `const`): value known at build time and inlined.
4. **Convention only** (Python `UPPER_CASE`, Ruby constants): nothing stops reassignment.

**Experiment:** declare a constant array/list/object, try to (a) reassign it and (b) mutate its content. Record what each language allows.

---

## 5. Types and type systems

### 5.1 Questions
- [ ] **Static or dynamic** typing? **Strong or weak**? **Nominal or structural** (same name vs same shape)?
- [ ] Is there **type inference**? How far does it go?
- [ ] What are the **primitive** types? What are their **sizes and ranges**?
- [ ] What is the default **integer** type? Does it **overflow** (wrap, panic, error, become bigger)? Is there an **arbitrary-precision** type?
- [ ] How is **floating point** represented (IEEE-754)? Is there a **decimal** type for money?
- [ ] How are **booleans** represented? What counts as **truthy/falsy**?
- [ ] How are **characters** and **strings** represented (bytes, UTF-8, UTF-16, code points)? Are strings **mutable**?
- [ ] How is "**no value**" represented (`null`, `nil`, `None`, `undefined`, `Option`, `Optional`)? Can any variable be null (the "billion-dollar mistake")?
- [ ] Are there **user-defined types**: struct, class, enum, tuple, record, union/sum type, interface/trait/protocol?
- [ ] Are there **generics / templates**? Are they erased at runtime (Java, TS) or specialized (C++, Rust)?
- [ ] Is there an **"any"/top type** and a **"never"/bottom type**?
- [ ] Can types be **annotated optionally** (Python hints, TS) and are they checked at runtime?

### 5.2 Built-in types at a glance

| Language | Integers | Floats | Boolean | Text | "Nothing" | Notes |
|---|---|---|---|---|---|---|
| JS | one `number` (IEEE double) + `BigInt` | same `number` | `boolean` | `string` (UTF-16, immutable), `Symbol` | `null` **and** `undefined` | Safe integer range is ±2^53-1. Everything else is an object. |
| Python | `int` (arbitrary precision) | `float` (double), `Decimal`, `Fraction` | `bool` (subclass of `int`) | `str` (Unicode, immutable), `bytes` | `None` | Everything is an object. |
| Java | `byte short int long` (8/16/32/64-bit, signed, wrap on overflow) | `float double` | `boolean` | `String` (immutable object), `char` (UTF-16 unit) | `null` | Primitives vs wrapper objects (`int` vs `Integer`). |
| C# | `sbyte..long`, unsigned variants, `BigInteger` | `float double decimal` | `bool` | `string` (immutable), `char` | `null` (nullable reference types opt-in) | Value types (struct) vs reference types (class). |
| C | `char short int long` (size platform-dependent), `stdint.h` fixed widths | `float double` | `_Bool`/`bool` (C99+) | `char[]` NUL-terminated | `NULL` pointer | Signed overflow is **undefined behavior**. |
| C++ | like C + `std::` types | same | `bool` | `std::string` (mutable) | `nullptr`, `std::optional` | Many ways to do one thing. |
| Go | `int int8..int64 uint..` | `float32 float64` | `bool` | `string` (immutable bytes, UTF-8), `rune` | `nil`, zero values | No implicit numeric conversion. |
| Rust | `i8..i128, u8..u128, isize/usize` | `f32 f64` | `bool` | `String` (owned, mutable), `&str` (borrowed), `char` (Unicode scalar) | **No null**: `Option<T>` | Overflow panics in debug builds, wraps in release by default. |
| Kotlin | `Byte Short Int Long` | `Float Double` | `Boolean` | `String` | `null` only for `T?` types | Compile-time null safety. |
| Swift | `Int` (+ sized variants) | `Float Double` | `Bool` | `String` (Unicode-correct), `Character` | `nil` only for `T?` | Optionals everywhere. |
| PHP | `int` | `float` | `bool` | `string` (bytes) | `null` | Weak typing; `declare(strict_types=1)` tightens it. |
| Ruby | `Integer` (arbitrary precision) | `Float`, `BigDecimal` | `true/false` | `String` (mutable), `Symbol` | `nil` | Everything is an object, even `nil`. |

### 5.3 Truthiness (what counts as false in `if (x)`?)

| Language | Falsy values | Everything else |
|---|---|---|
| JS | `false 0 -0 0n "" null undefined NaN` | truthy (including `[]`, `{}`, `"0"`) |
| Python | `False None 0 0.0 "" [] () {} set()` and objects whose `__bool__`/`__len__` say so | truthy |
| Java / C# / Go / Rust / Kotlin / Swift | **Only a real boolean** is allowed in conditions | compile error otherwise |
| C / C++ | `0`, `NULL`, `nullptr`, `false` | truthy (any non-zero) |
| PHP | `false 0 0.0 "" "0" [] null` | truthy |
| Ruby | **only `false` and `nil`** | everything else, **including `0` and `""`** |

**Questions to ask:** Can I put an integer/string/null directly in an `if`? What is the idiomatic way to check "empty" and "missing"?

---

## 6. Memory: how each value is stored and behaves

This is the section that explains most "weird" behavior. Ask it for **every data type**.

### 6.1 Questions
- [ ] Where do values live: **stack**, **heap**, **static/global area**, **registers**? Who decides?
- [ ] For `b = a`: do I get a **copy** (value semantics) or a **second reference** to the same data (reference semantics)? Does it differ for primitives vs objects/collections?
- [ ] When I pass a value to a function: **pass by value**, **by reference**, or **by sharing** (reference copied by value)? Can the function change the caller's data?
- [ ] Which types are **immutable** (strings, numbers, tuples)? What happens when I "modify" them (new object)?
- [ ] How do I make a **shallow copy** vs a **deep copy**?
- [ ] Who frees memory (programmer, ownership/RAII, garbage collector, reference counting)? Can I get **memory leaks**, **dangling pointers**, **use-after-free**, **double free**, **cycles**?
- [ ] Is there **boxing/autoboxing** (primitive wrapped in an object)?
- [ ] How are **arrays/lists** laid out (contiguous memory, array of pointers)? Are they **fixed-size** or growable?
- [ ] How are **strings** stored (pointer+length, NUL-terminated, interned)?
- [ ] Is there **pointer** syntax or references? Can I do pointer arithmetic?
- [ ] What is the **identity** of an object? Can I print its address/id?
- [ ] What is the **maximum integer**? What happens past it?
- [ ] Is there **escape analysis** or other optimizations that change where things are allocated?

### 6.2 Memory model by language

| Language | Primitives | Objects / collections | Assignment `b = a` | Passing to functions | Memory management |
|---|---|---|---|---|---|
| **JS** | Immutable, copied by value (`number string boolean null undefined bigint symbol`) | Objects, arrays, functions are **references** | Primitives: copy. Objects: both names share one object | By sharing: the reference is copied; mutating the object is visible to the caller, re-assigning the parameter is not | GC |
| **Python** | Everything is an object; names are **references**; small ints/strings may be cached | Lists/dicts/sets are mutable objects; tuples/str/int immutable | Always "bind the name to the same object" | By sharing (a.k.a. pass by object reference) | Reference counting + cycle collector |
| **Java** | `int double boolean char...` stored directly (locals on stack, fields inside objects) | Objects on **heap**; variables hold references | Primitive: copy. Object: copies the *reference* | Always pass by value (references are values) | GC |
| **C#** | Value types (`struct`, `int`) copied; reference types (`class`) share | Heap for classes; structs often inline/stack | Value types copy; reference types share | By value by default; `ref`/`out`/`in` for by-reference | GC |
| **C** | Stored where declared (stack, static, or heap via `malloc`) | Structs are values; arrays decay to pointers | Struct assignment copies bytes; pointer assignment copies the address | By value; use pointers to mutate caller data | **Manual** (`malloc`/`free`) |
| **C++** | Like C | Value semantics for objects by default; pointers, references, smart pointers | Copy constructor; or **move** (`std::move`) | By value, by `&` reference, by pointer | RAII (destructors), smart pointers |
| **Go** | Values copied | Slices (ptr+len+cap), maps, channels are reference-like headers; structs are values | Struct: copy. Slice: copies the header, shares the backing array | By value (so slices/maps appear "shared") | GC; escape analysis decides stack vs heap |
| **Rust** | Values on stack by default | `Box`, `Vec`, `String` own heap memory | **Move**: ownership transfers; old name becomes invalid (unless the type is `Copy`) | Move, or borrow with `&` / `&mut` | **Ownership + borrowing**, no GC, freed at scope end |
| **Kotlin** | Compiles to JVM primitives where possible | Objects on heap | Same as Java | Always by value (reference copied) | GC |
| **Swift** | Structs/enums are **value types** (copy-on-write for collections) | Classes are **reference types** | Struct: copy. Class: share | By value (structs) or reference (classes); `inout` | ARC (reference counting) |
| **PHP** | Scalars copied | Arrays copied (copy-on-write); objects are handles | Array assign copies; object assign shares | Arrays by value unless `&` | Reference counting + GC |
| **Ruby** | Everything is an object; most are mutable (strings too) | Same | Shares the reference | By sharing | GC |

### 6.3 Behaviors to test in every language
1. **Aliasing test:** `a = [1,2,3]; b = a; b.append(4);` Does `a` change?
2. **Function mutation test:** write `f(list)` that appends to the parameter; then a version that re-assigns the parameter. What does the caller see?
3. **String mutation test:** can I change one character in place? If not, what does a "change" create?
4. **Integer overflow test:** add 1 to the maximum integer. Wrap, error, panic, bigger number, undefined behavior?
5. **Float test:** `0.1 + 0.2 == 0.3`? What is printed?
6. **Copy test:** make a shallow copy of a nested list/object, mutate the inner item, check the original. Then a deep copy.
7. **Null test:** use a missing value (call a method on null/None/nil/undefined). What error and when (compile, run)?

### 6.4 Special storage ideas worth knowing
- **Stack vs heap:** stack = fast, automatic, scope-bound; heap = flexible lifetime, needs management.
- **String interning / pools:** Java and Python may reuse identical string literals; that is why `==` vs `equals`/`is` matters.
- **Integer caching:** Java caches `Integer` objects in about -128..127; CPython caches small ints. Never rely on identity of numbers.
- **Struct padding/alignment and endianness:** matter in C/C++/Rust/Go when dealing with binary data.
- **Copy-on-write:** Swift collections, PHP arrays, some string implementations share data until one side changes.
- **Immutable data structures:** persistent collections (Clojure, Scala, Immutable.js) share structure instead of copying.

---

## 7. Scope and lifetime

**Scope** = where a name is visible. **Lifetime** = how long the value lives. They are not the same.

### 7.1 Questions
- [ ] What scope levels exist: **global/module/file/package, class, function, block, closure/enclosing**?
- [ ] Is there **block scope** (`if`/`for`/`{}` creating a new scope) or only function scope?
- [ ] What is the **name-lookup order**? (Python: LEGB = Local, Enclosing, Global, Built-in.)
- [ ] What is **hoisting**? Can I use a name before its declaration line?
- [ ] Can inner scopes **shadow** outer names? Is it an error or a warning?
- [ ] How do I **read/write a global** from inside a function (`global`, `nonlocal`, explicit package access)?
- [ ] What is a **closure**? Does a function remember variables from where it was **defined**? By reference or by value?
- [ ] Are **loop variables** new per iteration or one shared variable? (Classic closure-in-loop bug.)
- [ ] What happens to a variable **after its scope ends** (destroyed, kept alive by a closure, dropped by Rust)?
- [ ] Is there **static / class-level / thread-local** storage?
- [ ] Are globals **initialized in a defined order** across files/modules?

### 7.2 Scope rules by language

| Language | Global / module | Function scope | Block scope | Notable rules |
|---|---|---|---|---|
| **JS** | Global object (scripts); module scope (ES modules) | `var` is function-scoped | `let`, `const` are block-scoped | `var` is hoisted & initialized to `undefined`; `let/const` hoisted but unusable before declaration (TDZ). Function declarations are hoisted fully. Closures capture variables by reference. `for (let i...)` creates a new `i` per iteration; `for (var i...)` shares one. |
| **Python** | Module-level names | Each function has its own local scope | **No block scope** for `if/for/while/with` (variables leak out of them); comprehensions have their own scope | LEGB lookup. Assigning inside a function makes the name local unless `global`/`nonlocal`. Closures are **late-binding** (look up the variable when called). |
| **Java** | `static` fields (class-level); no free global variables | Method locals | Locals scoped to their `{}` block | A local cannot shadow another local in the same method. Lambdas can capture only **effectively final** locals. |
| **C#** | Static members, namespaces | Method locals | Block | Similar to Java; lambdas capture variables by reference (closures can see updates). |
| **C** | File-scope globals; `static` limits to the file; `extern` shares | Locals on stack | Block scope since C99 | Uninitialized locals are garbage. `static` locals keep value between calls. |
| **C++** | Namespaces, globals | Locals | Block | RAII: destructors run at end of scope. Lambda capture lists `[=]`, `[&]` are explicit. |
| **Go** | **Package level**; names starting with a Capital letter are exported | Function locals | Block (`if`/`for`/`switch` can have init statements) | `:=` can redeclare/shadow accidentally. Since Go 1.22 each `for` iteration has its own loop variable. |
| **Rust** | Items/modules; `static` | Locals | Block; shadowing is idiomatic | Value is **dropped at end of scope**. Borrow checker enforces lifetimes of references. Closures capture by reference/mutable reference/move. |
| **Kotlin** | Top-level declarations | Locals | Block | Lambdas capture variables; shadowing produces warnings. |
| **Swift** | Global/file scope | Locals | Block | Closures capture by reference; `[weak self]` to avoid cycles. |
| **PHP** | Global scope | Functions **cannot see globals** unless `global $x` / `$GLOBALS` | No block scope | Closures need `use ($x)` to capture. |
| **Ruby** | `$global` | `def` creates a **new scope that cannot see outer locals** | Blocks can see outer locals | Constants are lexically scoped. |

---

## 8. Type conversion and casting

### 8.1 Questions
- [ ] Which conversions happen **implicitly** (coercion, widening, auto-boxing)? Which require an **explicit cast/function**?
- [ ] How do I convert **string to number** (parse) and **number to string**? What happens with invalid input (exception, `NaN`, `None`, error value, default 0)?
- [ ] What happens converting a **float to int** (truncate, round, error)? A **big int to a small int** (wrap, saturate, panic)?
- [ ] What happens when I add **number + string**? **int + float**? **bool + int**?
- [ ] How do I **check a type at runtime** (`typeof`, `type()`, `isinstance`, `instanceof`, `is`, `as`)?
- [ ] How do I **cast between object types** (upcasting, downcasting)? What happens if it fails (exception, null, compile error)?
- [ ] Is there a **safe cast** vs an **unsafe cast**?
- [ ] How do I convert to/from **bytes**, **JSON**, **dates**?
- [ ] Is there a way to define **custom conversions** (`__str__`, `toString`, `From/Into`, `implicit operator`)?

### 8.2 Behavior by language

| Language | Implicit conversions | Explicit conversion / parsing | Failure behavior |
|---|---|---|---|
| **JS** | Very aggressive coercion: `"5" + 1` -> `"51"`, `"5" - 1` -> `4`, `[] + {}`, `null + 1` -> `1`, `undefined + 1` -> `NaN` | `Number("42")`, `parseInt("42px")`, `String(x)`, `Boolean(x)`, `BigInt(x)`, `+x` | `NaN` instead of errors |
| **Python** | Few: int -> float in math, bool is int. `"5" + 1` is a **TypeError** | `int("42")`, `float(x)`, `str(x)`, `bool(x)`, `list(x)` | `ValueError` / `TypeError` exceptions |
| **Java** | Widening numeric (`int` -> `long` -> `double`), autoboxing; string `+` converts anything to text | `(int) 3.9` -> 3 (truncate), `Integer.parseInt("42")`, `String.valueOf(x)`, `(Dog) animal` | `NumberFormatException`, `ClassCastException`; narrowing may overflow silently |
| **C#** | Implicit widening only; string `+` works | `(int)x`, `Convert.ToInt32`, `int.Parse`, `int.TryParse(out n)`, `as`, `is` | `FormatException`, `InvalidCastException`; `as` returns null |
| **C** | Many implicit conversions (integer promotions, int/float, signed/unsigned mixes) | `(int)x`, `atoi`, `strtol` | Signed overflow = UB; `atoi` can't report errors well; bad pointer casts = UB |
| **C++** | Like C, plus implicit constructors/conversion operators | `static_cast`, `dynamic_cast`, `reinterpret_cast`, `std::stoi` | `std::invalid_argument`, `bad_cast`; UB for bad reinterpret |
| **Go** | **None between numeric types**; must convert explicitly | `float64(i)`, `int(f)`, `strconv.Atoi("42")`, type assertion `v.(T)` | `Atoi` returns an `error`; assertion can panic or use `v, ok := x.(T)` |
| **Rust** | **None**; explicit always | `x as i64` (can truncate), `i64::from(x)` (lossless), `u8::try_from(x)` (checked), `"42".parse::<i32>()` | `Result`/`Option`, no exceptions |
| **Kotlin** | No implicit numeric widening | `x.toInt()`, `"42".toInt()`, `toIntOrNull()`, `as`, `as?`, `is` | `NumberFormatException`, `ClassCastException` or null with `?` |
| **Swift** | None | `Int("42")` (returns optional), `Double(x)`, `as?`, `as!` | `nil` or crash with `!` |
| **PHP** | Aggressive in loose mode (`"5" + 1` = 6, `"abc" == 0` changed in PHP 8) | `(int)$x`, `intval`, `(string)$x`, `settype` | Warnings/TypeError in strict types |
| **Ruby** | Few: `Integer + Float` works; `"5" + 1` raises TypeError | `to_i`, `to_f`, `to_s`, `Integer("42")` | `to_i` returns 0 for garbage; `Integer()` raises |

### 8.3 Must-test conversions
`"10" + 5`, `"10" * 2`, `"abc"` to number, `3.99` to int, `-3.99` to int, `255 + 1` in an 8-bit type, `true + 1`, `null/None` to string, `""` to boolean, string `"false"` to boolean.

---

## 9. Comparison and equality (per data type)

Equality is where languages differ most. For **every data type**, ask the three questions: **value equality? identity equality? ordering?**

### 9.1 Questions
- [ ] Which operator tests **value** equality? Which tests **identity** (same object in memory)?
- [ ] Does `==` perform **type coercion**? Is there a strict version (`===`)?
- [ ] How are **strings** compared (by value, by code point, locale-aware, case-sensitive)?
- [ ] How are **floats** compared (`NaN != NaN`, epsilon, `-0 == 0`)?
- [ ] How are **arrays/lists/tuples/maps/sets** compared (element-wise or by reference)?
- [ ] How are **objects/structs** compared? Can I define equality (`equals`, `__eq__`, `PartialEq`, `operator==`)? Must I also define **hash**?
- [ ] How do I compare **null/None/nil** safely?
- [ ] How are **different types** compared (`1 == "1"`, `1 == True`, `0 == false`)?
- [ ] How do I define **ordering** (`<`, `>`, `compareTo`, `__lt__`, `Comparable`, `Ord`) and **sort** with a custom key?
- [ ] Are **chained comparisons** allowed (`1 < x < 10`)?
- [ ] Is there a **three-way comparison** (`<=>`, `compareTo`, `cmp`)?
- [ ] How do I compare **dates/times**, **enums**, **bytes**?

### 9.2 Equality by language

| Language | Value equality | Identity equality | Gotchas |
|---|---|---|---|
| **JS** | `===` (strict, no coercion). `==` coerces. `Object.is` (distinguishes `NaN` and `-0`) | `===` on objects compares **reference** | `NaN !== NaN`; `null == undefined` is true but `null === undefined` false; `[] == false` is true (coercion); `[1,2] === [1,2]` is false; `typeof null === "object"` |
| **Python** | `==` (calls `__eq__`) | `is` (same object); `id(x)` | `[1,2] == [1,2]` True; `is None` is the idiom; `1 == True`; `0.1+0.2 != 0.3`; `float('nan') != float('nan')`; chained comparisons `1 < x < 5` work; `sorted(key=...)` |
| **Java** | `.equals()` for objects; `==` for primitives | `==` on objects compares **references** | `"a" == "a"` may be true (interning) but `new String("a") == "a"` false; `Integer` cache surprise at 127 vs 128; override `equals` **and** `hashCode`; `compareTo` for ordering; `Objects.equals` is null-safe |
| **C#** | `==` (overloaded for `string`, records), `.Equals()` | `ReferenceEquals` | Records compare by value; classes by reference unless overridden; `IComparable` for ordering |
| **C** | `==` on numbers/pointers | pointer `==` compares addresses | Strings need `strcmp`, structs can't use `==`; comparing floats with `==` is risky |
| **C++** | `==` (overloadable; `std::string`, `vector` compare by value) | compare pointers/addresses | `operator<=>` (C++20) generates all comparisons |
| **Go** | `==` works on comparable types (numbers, strings, structs/arrays of comparables, pointers, interfaces) | pointer `==` | **Slices, maps and functions can't be compared** (only to `nil`); `reflect.DeepEqual`/`slices.Equal` for deep comparison; strings compare byte-wise |
| **Rust** | `==` via `PartialEq`; `Eq` marks total equality | `std::ptr::eq` | `f64` is only `PartialEq` (NaN); `#[derive(PartialEq, Eq, PartialOrd, Ord, Hash)]`; no implicit cross-type comparison |
| **Kotlin** | `==` (calls `equals`), data classes compare by value | `===` | Nice: `==` is safe for null |
| **Swift** | `==` via `Equatable`; `Comparable` for ordering | `===` for classes | Optionals compare if wrapped type is Equatable |
| **PHP** | `===` strict; `==` loose | `===` on objects (same instance) | PHP 8 changed `0 == "abc"` to false; spaceship `<=>` |
| **Ruby** | `==` value; `eql?` strict-ish; `equal?` identity | `equal?` | `1 == 1.0` true but `1.eql?(1.0)` false; `<=>` for ordering, `Comparable` mixin |

### 9.3 Equality by data type: fill this table for your language

| Data type | `a == b` means | How to test identity | Ordering | Surprises |
|---|---|---|---|---|
| Integer | | | | overflow? mixed with float? |
| Float | | | | NaN, epsilon, -0 |
| Boolean | | | | is it an integer? |
| String | | | | case, Unicode normalization, locale |
| Null/None | | | | safe way to test? |
| Array/List | | | | element-wise or reference? |
| Map/Dict | | | | order-insensitive? |
| Set | | | | |
| Tuple/Struct | | | | |
| Object/Class instance | | | | custom equals + hash? |
| Enum | | | | |
| Function | | | | |
| Date/Time | | | | time zones |

---

## 10. Operators

**Questions**
- [ ] **Arithmetic:** What does `/` do on two integers (integer division in Java/C/Go/Rust; float division in JS/Python 3; use `//` in Python for floor division)? What is `%` for negative numbers (Python: sign of divisor; C/Java/JS/Go/Rust: sign of dividend)? Is there `**` (power)?
- [ ] **Increment:** Are `++`/`--` supported (JS, Java, C, Go as statement; **not** in Python, Rust, Swift 3+)?
- [ ] **Logical:** `&&`/`||`/`!` or `and`/`or`/`not`? Do they **short-circuit**? Do they return booleans or one of the operands (JS, Python, Ruby return an operand)?
- [ ] **Bitwise:** `& | ^ ~ << >>`; is `>>` arithmetic or logical (JS has `>>` and `>>>`)?
- [ ] **Assignment:** compound (`+=`), chained, destructuring, walrus (`:=` in Python 3.8+ is an expression).
- [ ] **Ternary/conditional expression:** `a ? b : c` vs `b if a else c` vs `if` as an expression.
- [ ] **Null-handling operators:** null-coalescing (`??` in JS/C#/PHP/Swift, `?:` Elvis in Kotlin), optional chaining (`?.`), safe call, unwrap.
- [ ] **String operators:** `+` concatenation? Repetition (`"ab" * 3` in Python)? Interpolation syntax?
- [ ] **Range/slice operators:** `a[1:3]`, `1..5`, `1...5`, `a[..n]`.
- [ ] **Spread/rest:** `...`, `*args`, `**kwargs`, `*` unpacking.
- [ ] **Membership:** `in`, `contains`, `includes`.
- [ ] **Operator precedence** table: where do I find it? **Operator overloading**: allowed or not?

---

## 11. Conditionals: if / else / switch / match

### 11.1 Questions
- [ ] What is the exact syntax of `if / else if / else` (`elif`, `elsif`, `else if`)? Are parentheses or braces required?
- [ ] What types are allowed as a condition (see **truthiness**, section 5.3)?
- [ ] Is `if` a **statement** or an **expression** that returns a value?
- [ ] Is there a **ternary** operator?
- [ ] Does `switch` **fall through** (C, Java, JS: yes unless `break`; Go, Rust, Swift: no)?
- [ ] What can `switch` match on (integers, strings, enums, ranges, types)? Is it **exhaustive** (compiler forces all cases)?
- [ ] Is there **pattern matching** (`match` in Python 3.10+, Rust, Kotlin `when`, C# `switch` expressions, Swift)?
- [ ] Are there **guard clauses**/early returns idioms? **Short-circuit** conditionals? **Null-safe** conditions?
- [ ] Is there **if-let / optional binding** to unwrap values in the condition?
- [ ] Is there `unless`/`until` (Ruby, Perl)?

### 11.2 Quick comparison

| Language | if/else keywords | Multi-branch | Ternary | Notes |
|---|---|---|---|---|
| JS / Java / C / C# / PHP | `if () {} else if () {} else {}` | `switch` (fall-through unless `break`) | `c ? a : b` | `switch` in JS uses strict equality |
| Python | `if: ... elif: ... else:` (indentation) | `match/case` (3.10+) | `a if c else b` | No parentheses needed; colon + indent |
| Go | `if x {} else if {} else {}` (no parentheses; braces required) | `switch` (no fall-through; no `break` needed; `fallthrough` keyword exists) | **none** | `if v := f(); v > 0 {}` init statement |
| Rust | `if c {} else if c {} else {}` is an **expression** | `match` (exhaustive; patterns, guards) | `if` expression | `if let Some(x) = opt {}` |
| Kotlin | `if` is an expression | `when` (powerful, exhaustive for sealed types) | `if` expression | no ternary operator |
| Swift | `if let`, `guard let ... else { return }` | `switch` (exhaustive, no fall-through) | `c ? a : b` | `guard` for early exit |
| Ruby | `if/elsif/else/end`, `unless`, modifier form `x if y` | `case/when` | `c ? a : b` | `if` returns a value |

---

## 12. Loops: how many kinds and how they behave

### 12.1 Questions
- [ ] **How many loop constructs** exist? Which is the idiomatic default?
- [ ] Is there a classic **C-style `for`** (init; condition; step)?
- [ ] Is there a **`for-each`** over collections? Over what can it iterate (any **iterable**/iterator)?
- [ ] Is there a **`while`**, **`do-while`** (runs at least once), infinite loop (`loop`, `while true`, `for {}`)?
- [ ] What do **`break`**, **`continue`**, labeled break (`outer:`), `return` inside loops do? Is there a loop **`else`** (Python)?
- [ ] When iterating a dict/map: in what **order**? Key, value, or both?
- [ ] What happens if I **modify the collection while iterating**?
- [ ] Is the **loop variable** scoped to the loop, shared across iterations, or new per iteration (closure capture)?
- [ ] Are there **functional iteration** methods (`map`, `filter`, `reduce`, `forEach`) and how do they differ from loops (can't `break` from `forEach`)?
- [ ] Are there **comprehensions/generators/lazy iterators**?
- [ ] How do I loop with an **index** (`enumerate`, `entries()`, `withIndex`)? Over **ranges** (`range(n)`, `0..<n`, `1..=n`)?
- [ ] How do I loop over **two sequences** at once (`zip`)? **Reverse**? **Step by k**?
- [ ] Is there **tail-call optimization** (relevant for recursion as loops)? (Most mainstream languages: no.)

### 12.2 Loop constructs by language

| Language | Loop kinds | Count | Key behaviors |
|---|---|---|---|
| **JavaScript** | `for(;;)`, `while`, `do...while`, `for...in` (enumerates **keys**, including inherited; avoid for arrays), `for...of` (iterates **values** of iterables), `for await...of` (async iterables), array methods `forEach/map/filter/reduce` | ~6 + methods | `forEach` can't be stopped with `break`; `for (let i...)` gets a fresh `i` per iteration; labels supported |
| **Python** | `for x in iterable`, `while`; loop `else` clause; comprehensions/generator expressions | 2 statements (+ comprehensions) | **No C-style for, no do-while**. `for` always uses the iterator protocol; `range()`, `enumerate()`, `zip()`; `else` runs if no `break` |
| **Java** | `for(;;)`, enhanced `for (T x : iterable)`, `while`, `do-while`, `Iterator`, `stream().forEach` | 4 + streams | Modifying a list while iterating -> `ConcurrentModificationException`; labeled break/continue |
| **C#** | `for`, `foreach`, `while`, `do-while`, LINQ | 4 | `foreach` over `IEnumerable`; can't modify the iterated collection |
| **C** | `for`, `while`, `do-while`, `goto` | 3 (+goto) | No foreach; arrays don't know their length |
| **C++** | C loops + **range-based for** (`for (auto& x : v)`), `std::for_each`, algorithms | 4 + algorithms | Iterators; use `auto&` to avoid copies; invalidated iterators are UB |
| **Go** | **Only `for`**: C-style, condition-only (`for cond {}`), infinite (`for {}`), and `for i, v := range x` (slices, maps, strings, channels, and ints/functions in recent versions) | **1 keyword, 4 forms** | Map iteration order is intentionally randomized; per-iteration loop variables (Go 1.22+) |
| **Rust** | `loop` (infinite; `break value` returns a value), `while`, `while let`, `for x in iter` | 4 | `for` consumes an iterator; ownership matters (`.iter()`, `.iter_mut()`, `.into_iter()`); ranges `0..n`, `0..=n`; labels |
| **Kotlin** | `for (x in coll)`, `while`, `do-while`, `repeat(n)`, `forEach` | 4 | Ranges `1..5`, `until`, `downTo`, `step` |
| **Swift** | `for-in`, `while`, `repeat-while` | 3 | `0..<n`, `0...n`, `stride(from:to:by:)` |
| **PHP** | `for`, `foreach ($a as $k => $v)`, `while`, `do-while` | 4 | `foreach` iterates a copy of arrays unless by reference |
| **Ruby** | `while`, `until`, `for`, `loop do`, block iterators (`each`, `times`, `upto`, `map`) | idiom: **iterators with blocks** | `break`/`next`; everything is a method taking a block |

### 12.3 Loop experiments
1. Print 1..5 using every available loop form.
2. Loop over a dict/map and print keys, then values, then both. Is the order stable?
3. Remove items from a list while iterating. What breaks?
4. Create 3 closures in a loop that each print the loop variable. Which numbers print?
5. Break out of nested loops.
6. Loop with index and step 2, and in reverse.
7. Make an infinite loop with a break condition.

---

## 13. Functions

### 13.1 Questions
- [ ] **Declaration syntax**: keyword (`function`, `def`, `fn`, `func`, `fun`), return type position, are parentheses/braces required?
- [ ] Are functions **first-class** (can be stored in variables, passed as arguments, returned)?
- [ ] **Parameters:** default values? named/keyword arguments? variadic (`*args`, `...rest`, `params`, `vararg`)? optional parameters? positional-only?
- [ ] How are arguments **passed** (value, reference, sharing)? Can the function **mutate** the caller's data? (see section 6)
- [ ] **Return values:** single or multiple (tuples; Go returns multiple values)? What is returned if there is no `return` (`undefined`, `None`, `void`, unit `()`)?
- [ ] **Overloading:** multiple functions with the same name but different parameters (Java, C#, C++: yes; Python, JS, Go, Rust: no)?
- [ ] **Anonymous functions / lambdas / closures:** syntax and capture rules?
- [ ] **Arrow/short forms**; **method vs function** (is `this`/`self` implicit or explicit?).
- [ ] Is **recursion** supported; any depth limit; tail-call optimization?
- [ ] **Generics** in functions? **Higher-order** functions (`map/filter/reduce`)?
- [ ] **Hoisting:** can I call a function before it is defined (JS function declarations: yes; Python: only if the call happens after definition executes)?
- [ ] **Generators/coroutines:** `yield`, `async`, `await`?
- [ ] **Decorators/annotations/attributes** that wrap functions?
- [ ] **Pure functions and side effects:** does the language help with purity (Rust `const fn`, Haskell)?
- [ ] How do I write **documentation** and **tests** for a function?

### 13.2 Syntax comparison

| Language | Declaration | Anonymous | Default args | Multiple returns | Overloading |
|---|---|---|---|---|---|
| JS | `function f(a, b = 2) {}` / `const f = (a, b) => a + b` | arrow `=>`, `function(){}` | yes | return array/object (destructure) | no |
| Python | `def f(a, b=2): ...` | `lambda a: a+1` (single expression) | yes (evaluated **once** at definition: mutable-default trap) | returns tuple | no (`functools.singledispatch`) |
| Java | `int f(int a) { }` | lambda `(a) -> a + 1` | **no** (use overloads) | wrap in object/record | yes |
| C# | `int F(int a, int b = 2)` | `a => a + 1` | yes, named args | tuples | yes |
| C | `int f(int a) { }` | none (function pointers) | no | via pointers/struct | no |
| C++ | `int f(int a, int b = 2)` | `[](int a){ return a; }` | yes | `std::tuple`, structured bindings | yes |
| Go | `func f(a int) int {}` | `func(a int) int {}` | no | **multiple return values** `(int, error)` | no |
| Rust | `fn f(a: i32) -> i32 { a + 1 }` (last expression is returned) | `\|a\| a + 1` | no | tuples | no (use traits/generics) |
| Kotlin | `fun f(a: Int = 2): Int = a + 1` | `{ a -> a + 1 }` | yes, named args | `Pair`, data class | yes |
| Swift | `func f(_ a: Int, b: Int = 2) -> Int` | `{ a in a + 1 }` | yes, argument labels | tuples | yes |
| PHP | `function f($a, $b = 2) {}` | `fn($a) => $a + 1` | yes | arrays | no |
| Ruby | `def f(a, b = 2) ... end` | `->(a) { a + 1 }`, blocks, procs | yes, keyword args | arrays | no |

---

## 14. Built-in data structures

### 14.1 Questions (ask for each: array/list, dictionary/map, set, tuple, queue/stack, struct)
- [ ] What is the **literal syntax**? How do I create, read, update, delete, check membership, get length?
- [ ] **Ordered?** **Duplicates?** **Mutable?** **Fixed or growable size?** **Homogeneous or mixed types?**
- [ ] **Indexing:** zero-based? Negative indices? Out-of-range behavior (exception, `undefined`, panic)?
- [ ] **Slicing**: syntax and whether it copies.
- [ ] **Time complexity** of append, insert, lookup, delete.
- [ ] What can be a **map key** (hashable/immutable types only)?
- [ ] **Sorting:** in place or new list? Stable? Custom comparator?
- [ ] **Iteration order** guaranteed?
- [ ] **Copy semantics:** shallow vs deep.
- [ ] **Immutable variants:** (`tuple`, `frozenset`, `Object.freeze`, `List.of`, `readonly`).
- [ ] **Multi-dimensional** arrays? Matrices?
- [ ] **Comprehension / functional** helpers (`map`, `filter`, `reduce`, streams).

### 14.2 Overview

| Language | Array/List | Map | Set | Tuple/Struct | Notes |
|---|---|---|---|---|---|
| JS | `Array` (dynamic, mixed) | `Object`, `Map` | `Set` | none (arrays/objects) | `Map` keeps insertion order and allows any key |
| Python | `list`, `array`, NumPy | `dict` (insertion-ordered) | `set`, `frozenset` | `tuple` (immutable), `namedtuple`, `dataclass` | List/dict/set comprehensions |
| Java | arrays `int[]` (fixed), `ArrayList` | `HashMap`, `TreeMap`, `LinkedHashMap` | `HashSet`, `TreeSet` | records (14+), classes | Generics; `List.of` immutable |
| C# | `T[]`, `List<T>` | `Dictionary<K,V>` | `HashSet<T>` | tuples, `struct`, `record` | LINQ |
| C | fixed arrays, pointers | none (build your own) | none | `struct` | no bounds checking |
| C++ | `std::array`, `std::vector` | `std::map`, `std::unordered_map` | `std::set` | `struct`, `std::tuple` | STL algorithms |
| Go | arrays (fixed), **slices** | `map[K]V` | `map[T]struct{}` idiom | `struct` | Slices share backing arrays |
| Rust | `[T; N]`, `Vec<T>` | `HashMap`, `BTreeMap` | `HashSet` | tuples, `struct` | Ownership affects use |
| Kotlin | `Array`, `List` (read-only view), `MutableList` | `Map`, `MutableMap` | `Set` | `data class`, `Pair` | Read-only vs mutable interfaces |
| Swift | `Array` | `Dictionary` | `Set` | tuples, `struct` | Value types, copy-on-write |
| PHP | `array` (ordered map that serves as list and dict) | same `array` | none built-in (use keys) | none | One type for everything |
| Ruby | `Array` | `Hash` | `Set` | `Struct` | Everything mutable unless frozen |

---

## 15. Strings and text

**Questions**
- [ ] Quote styles (single, double, backtick, triple quotes, raw strings, heredoc)? **Multiline** strings?
- [ ] **Interpolation** syntax (`${x}`, `f"{x}"`, `"\(x)"`, `$"{x}"`, `#{x}`)?
- [ ] **Immutable?** What does "modify" create? Cost of `+=` in loops (use builder/join)?
- [ ] **Encoding**: UTF-8, UTF-16, bytes? What is the `length` of `"é"` or an emoji (code units vs code points vs graphemes)?
- [ ] **Indexing/slicing** by byte or character?
- [ ] Case, trim, split, join, replace, contains, starts/ends with, format, padding.
- [ ] **Comparison** and **sorting** (case sensitivity, locale).
- [ ] **Regex** support: built-in literal, library, flavor?
- [ ] **Escape sequences**; **Unicode normalization**.
- [ ] Converting **to/from numbers**, **bytes**, **JSON**.

---

## 16. Objects and OOP

### 16.1 Questions
- [ ] Is it **class-based** (Java, C#, Python, Ruby), **prototype-based** (JS: classes are sugar over prototypes), or **struct + methods/traits** (Go, Rust)?
- [ ] How do I define a **class/struct**, **create an object**, and call a **method**? What is the **constructor** (`constructor`, `__init__`, `init`, same name as class, `new`)?
- [ ] How is the **current instance** referenced (`this`, `self`, implicit)? Is it **explicit** in the method signature (Python `self`, Rust `&self`) or **implicit** (Java `this`)? Can `this` change depending on *how* a method is called (JS: yes!)?
- [ ] **Fields/properties/attributes:** instance vs class/static; default values; **getters/setters/properties**?
- [ ] **Inheritance:** single or multiple? `extends`, `:`, `(Parent)`? How to call the parent (`super`)? **Method overriding**, **abstract** classes, **final/sealed** classes?
- [ ] **Interfaces / traits / protocols / mixins / extension methods**: how does the language express shared behavior? **Explicit** implementation (`implements`) or **implicit/structural** (Go interfaces, TypeScript, Python duck typing)?
- [ ] **Polymorphism:** subtype, parametric (generics), ad-hoc (overloading, traits)?
- [ ] **Composition vs inheritance:** which does the language encourage?
- [ ] **Special/magic methods:** how do I customize `toString`, equality, hashing, iteration, indexing, `+`, `len`, calling an object, context managers? (Python dunders `__str__`, `__eq__`, `__iter__`; Java `toString/equals/hashCode`; C# `ToString/IEquatable`; Rust traits `Display/PartialEq/Iterator`; JS `toString`, `Symbol.iterator`.)
- [ ] **Data-carrier types:** `record` (Java/C#), `data class` (Kotlin), `dataclass` (Python), `struct` (Go/Rust/Swift), `case class` (Scala).
- [ ] **Enums:** simple constants or algebraic data types with data (Rust, Swift, Kotlin sealed classes)?
- [ ] **Static members**, **singletons**, **nested/inner classes**, **anonymous classes**.
- [ ] **Object lifecycle:** construction order, destructors/finalizers (`__del__`, `Drop`, `deinit`, `finalize`), when they run.
- [ ] **Reflection / introspection:** list attributes, call methods by name.
- [ ] **Copying/cloning** objects.
- [ ] **Immutability** support for objects.
- [ ] **Metaprogramming:** decorators, annotations, macros, metaclasses, proxies.

### 16.2 OOP model by language

| Language | Model | Instance reference | Inheritance | Shared behavior | Special-method style |
|---|---|---|---|---|---|
| JS | Prototype chain; `class` syntax | `this` (depends on call site; arrow functions capture lexical `this`) | single (`extends`) | mixins by composition | `toString`, `valueOf`, `Symbol.iterator`, getters/setters, Proxy |
| Python | Class-based; everything is an object | explicit `self` | **multiple** (MRO) | duck typing, ABCs, Protocols | **Dunder methods**: `__init__ __repr__ __str__ __eq__ __hash__ __len__ __getitem__ __iter__ __next__ __enter__ __exit__ __call__ __add__ ...`; decorators `@property`, `@classmethod`, `@staticmethod` |
| Java | Class-based, everything (except primitives) in a class | implicit `this` | single + interfaces (default methods) | `interface`, `abstract class` | override `toString equals hashCode compareTo`; annotations |
| C# | Class-based | `this` | single + interfaces | `interface`, extension methods | `ToString`, operator overloading, properties `{ get; set; }`, `IDisposable`, indexers |
| C++ | Class-based, multiple inheritance, value semantics | `this` pointer | multiple | templates, abstract classes | operator overloading, constructors/destructors, rule of 3/5/0 |
| Go | **No classes**; `struct` + methods; composition by embedding | explicit receiver `(r *T)` | none (embedding) | **implicit interfaces** (satisfied by having the methods) | `String()`, `Error()` conventions (`fmt.Stringer`, `error`) |
| Rust | **No classes**; `struct`/`enum` + `impl`; `trait` | explicit `self`, `&self`, `&mut self` | none (traits + composition) | **traits** (explicit `impl Trait for Type`) | traits: `Display Debug Clone PartialEq Iterator Drop Add` |
| Kotlin | Class-based, concise | `this` | single + interfaces | interfaces, extension functions, delegation (`by`) | `data class`, operator conventions, properties |
| Swift | Classes (reference), structs/enums (value), protocols | `self` | single (classes) | **protocols** + extensions | protocol conformances, property wrappers |
| PHP | Class-based | `$this` | single + interfaces + traits | interfaces, traits | magic methods `__construct __toString __get __set __call` |
| Ruby | Class-based; everything is an object; open classes | `self` | single + modules (mixins) | modules `include`/`extend` | `to_s`, `==`, `each` + `Enumerable`, `method_missing`, `<=>` |

---

## 17. Access control: public, private, protected

### 17.1 Questions
- [ ] What visibility levels exist (`public`, `private`, `protected`, `internal`/package-private, `fileprivate`, `pub(crate)`)?
- [ ] What is the **default** visibility when I write nothing?
- [ ] Is **private** enforced by the **compiler/runtime**, or only by **convention**?
- [ ] What is the unit of privacy: **class**, **file**, **module/package/crate**, **assembly**?
- [ ] Can **tests** or reflection bypass it?
- [ ] How do I **expose read-only** access (getter only, `readonly`, `val`)?
- [ ] How do I control what a **module/package exports**?

### 17.2 Visibility by language

| Language | Keywords / mechanism | Default | Enforced? |
|---|---|---|---|
| **Java** | `public`, `protected`, (package-private = no keyword), `private`; modules | package-private | Yes (reflection can bypass) |
| **C#** | `public`, `protected`, `internal`, `private`, `protected internal`, `private protected`, `file` | `private` for members, `internal` for types | Yes |
| **C++** | `public`, `protected`, `private`, `friend` | `private` in `class`, `public` in `struct` | Compile-time only |
| **Python** | **Convention**: `_x` (internal), `__x` (name-mangled to `_Class__x`), no keywords | everything public | **Not enforced** ("we are all consenting adults") |
| **JS** | `#field` (true private in classes), closures, module exports; `_x` is only a convention | public | `#private` is enforced by the engine |
| **TS** | `public`, `private`, `protected`, `readonly` (compile-time only), plus JS `#private` | public | `private` removed at runtime |
| **Go** | **Capitalization**: `Name` exported, `name` package-private | package-private if lowercase | Yes (package-level) |
| **Rust** | `pub`, `pub(crate)`, `pub(super)`; private by default | **private** (module-level) | Yes |
| **Kotlin** | `public` (default), `internal`, `protected`, `private` | `public` | Yes |
| **Swift** | `open`, `public`, `internal` (default), `fileprivate`, `private` | `internal` | Yes |
| **PHP** | `public`, `protected`, `private` | `public` | Yes |
| **Ruby** | `public`, `protected`, `private` (methods only; instance variables are always private to the object) | `public` | Yes (but `send` can bypass) |
| **C** | `static` (file-private) and headers | external linkage | Linker-level |

---

## 18. Error handling

### 18.1 Questions
- [ ] Which model: **exceptions** (try/catch/throw), **return values** (error codes, `Result`, `(value, err)`), **optional/null**, or **panic/abort**?
- [ ] What is the syntax: `try/catch/finally`, `try/except/else/finally`, `if err != nil`, `Result<T,E>` with `?`, `defer`, `using`/`with`/RAII for cleanup?
- [ ] Are errors **checked** by the compiler (Java checked exceptions, Rust `Result` must-use) or can they be ignored?
- [ ] What is the **exception hierarchy**? Can I define **custom errors**? Can I **wrap/chain** causes?
- [ ] What happens on an **uncaught** error (crash, stack trace, exit code)? Is there a global handler?
- [ ] How do I **guarantee cleanup** (`finally`, `defer`, `with`, `using`, `Drop`)?
- [ ] What counts as a **runtime error vs logic bug** (assertions, panics, index out of range, null dereference, divide by zero, integer overflow)?
- [ ] How do I get a **stack trace** and **log** errors?
- [ ] How do errors behave in **async/concurrent** code (rejected promises, unobserved task exceptions, goroutine panics)?

### 18.2 Models

| Language | Primary model | Cleanup | Notes |
|---|---|---|---|
| JS | `throw`/`try/catch/finally`; promises reject; `async/await` uses try/catch | `finally` | Can throw any value; unhandled rejection can crash Node |
| Python | Exceptions; EAFP style ("ask forgiveness") | `finally`, `with` context manager | Rich hierarchy; `raise ... from e` chains causes |
| Java | Exceptions: **checked** (declared) + unchecked (runtime) | `finally`, try-with-resources | `throws` clause |
| C# | Exceptions | `finally`, `using` | `TryParse` pattern for expected failures |
| C | Return codes, `errno`, `NULL`; no exceptions | manual `goto cleanup` | Easy to ignore errors |
| C++ | Exceptions (optional) + error codes | RAII destructors | Many projects ban exceptions |
| Go | **Errors are values**: `val, err := f(); if err != nil {...}`; `panic/recover` for exceptional cases | `defer` | Verbose but explicit; `errors.Is/As`, wrapping with `%w` |
| Rust | `Result<T,E>` and `Option<T>`; `?` operator propagates; `panic!` for bugs | `Drop` | No exceptions; compiler forces handling |
| Kotlin | Exceptions (all unchecked) + `Result`, nullable types | `finally`, `use` | |
| Swift | `throws`/`try`/`catch`, optionals, `Result` | `defer` | `try?`, `try!` |
| PHP | Exceptions + legacy errors/warnings | `finally` | `Error` vs `Exception` |
| Ruby | `begin/rescue/ensure`, `raise` | `ensure` | `retry` keyword |

---

## 19. Concurrency and asynchronous programming

### 19.1 Questions
- [ ] What is the **concurrency model**: OS threads, green threads/goroutines, event loop + callbacks, async/await, actors, processes?
- [ ] Is code **single-threaded by default**? Is there a **global interpreter lock** limiting parallelism (Python)?
- [ ] How do I write **asynchronous** code: callbacks, **Promises/Futures/Tasks**, `async/await`, coroutines? How is **"async"** different from **"parallel"**?
- [ ] What is the **runtime/scheduler** (JS event loop with microtasks vs macrotasks; Go scheduler; Tokio; .NET thread pool)?
- [ ] Which operations **block**? How do I avoid **blocking the main/event-loop thread**?
- [ ] How do I **share data safely**: locks/mutexes, atomics, channels, immutable data, ownership rules (Rust's `Send/Sync`)?
- [ ] What are **race conditions** / **deadlocks** and which tools detect them?
- [ ] How do I **cancel**, add **timeouts**, **limit concurrency**, **wait for many tasks** (`Promise.all`, `asyncio.gather`, `WaitGroup`)?
- [ ] How do errors travel through async code?
- [ ] How do I do **CPU-bound** parallel work vs **I/O-bound** concurrency?

### 19.2 Models

| Language | Main model | Async syntax | Parallelism |
|---|---|---|---|
| **JS** | Single-threaded **event loop**; callbacks -> **Promises** -> `async/await`; microtask queue (promises) runs before macrotasks (timers) | `async function`, `await`, `Promise.all/race/allSettled` | Worker threads / Web Workers |
| **Python** | Threads (GIL limits CPU parallelism), `multiprocessing`, **`asyncio`** (event loop, coroutines) | `async def`, `await`, `asyncio.gather` | processes; free-threaded builds are experimental |
| **Java** | OS threads, executors, `CompletableFuture`, virtual threads (Java 21+) | `CompletableFuture`, structured concurrency (evolving) | true multi-threading |
| **C#** | Thread pool, `Task`, `async/await` | `async Task<T>`, `await` | true parallelism (`Parallel`, PLINQ) |
| **C/C++** | OS threads (`pthread`, `std::thread`), atomics, coroutines (C++20) | `co_await` (C++20) | true parallelism; data races are UB |
| **Go** | **Goroutines** (`go f()`) + **channels**; scheduler multiplexes onto threads | no async keyword | built in; `sync.WaitGroup`, `Mutex`, `context` |
| **Rust** | Threads + `async/await` (needs a runtime like Tokio); ownership prevents data races at compile time | `async fn`, `.await`, futures are lazy | `Send`/`Sync` traits |
| **Kotlin** | **Coroutines** (`suspend` functions, structured concurrency) | `suspend`, `launch`, `async` | dispatchers |
| **Swift** | `async/await`, actors, structured concurrency | `async`, `await`, `actor` | |
| **PHP** | Request-per-process; fibers, extensions (Swoole) | `Fiber` | |
| **Ruby** | Threads (GVL), Fibers, Ractors | | |

---

## 20. Modules, packages and dependencies

**Questions**
- [ ] How do I **split code into files** and **import** it (`import`, `require`, `use`, `#include`, `using`, `package`)?
- [ ] What is the **unit of organization** (file = module in Python/JS, package = directory in Go/Java, crate in Rust, assembly/namespace in C#)?
- [ ] How are **names exported** (`export`, `pub`, capitalization, `__all__`, default exports)?
- [ ] How are **circular imports** handled?
- [ ] What is the **package manager** and **manifest file** (`npm`/`package.json`, `pip`/`pyproject.toml`, `Maven`/`Gradle`, `NuGet`, `Cargo.toml`, `go.mod`, `Composer`, `Bundler`)? Is there a **lock file**?
- [ ] How is **versioning** done (semver ranges)? How are **virtual environments** / isolated dependency sets handled?
- [ ] Where do libraries get installed? How do I **publish** a package?
- [ ] What is the **standard project layout**?
- [ ] How do **build** scripts, **tasks**, **monorepos** work?

---

## 21. Language-unique concepts ("what is special here?")

Every language has 3-8 ideas that don't exist (or are central only) in that language. For a new language, ask: **"Which concept would confuse someone coming from another language?"** Find these in the docs' "tour"/"gotchas" pages. Known examples:

| Language | Unique or defining concepts | Question to ask about each |
|---|---|---|
| **JavaScript** | **Promises** and `async/await`; **event loop** (call stack, microtask & callback queues); **prototypes**; **closures everywhere**; `this` binding rules; hoisting & TDZ; `==` coercion; `typeof null`; first-class functions; `undefined` vs `null`; ES modules vs CommonJS; truthy/falsy; `NaN`; destructuring/spread; optional chaining `?.`, `??` | What runs when? What does `this` equal here? What does a Promise represent and in which queue do its callbacks run? |
| **TypeScript** | Structural typing; type erasure; union/intersection/literal types; generics; type narrowing; `any`/`unknown`/`never`; declaration files | What survives to runtime? Where can types lie (casts, `any`)? |
| **Python** | **Dunder (magic) methods**; **decorators**; **generators/`yield`**; **context managers (`with`)**; duck typing; list/dict **comprehensions**; indentation syntax; everything is an object; **GIL**; `*args/**kwargs`; mutable default arguments; `is` vs `==`; LEGB scope; metaclasses; `@property`; type hints (optional) | Which protocol does this dunder implement? What does iteration call under the hood? |
| **Java** | **JVM**; classes for everything; **interfaces** & generics (type erasure); **checked exceptions**; garbage collector; annotations; streams/lambdas; packages/modules; `null` & `Optional`; boxing; records; `equals/hashCode` contract | What is on the heap? What does the JVM do at class loading? |
| **C#** | **LINQ**; properties; `async/await` + `Task`; delegates/events; value vs reference types; nullable reference types; extension methods; `IDisposable`/`using`; generics (reified) | Which types are copied vs shared? |
| **C** | **Pointers & manual memory**; undefined behavior; header files & preprocessor; no bounds checking; NUL-terminated strings; `sizeof`; `struct` layout | Who owns this memory? What's undefined here? |
| **C++** | **RAII**; templates; move semantics; STL; references vs pointers; rule of 0/3/5; `const` correctness; UB; operator overloading; smart pointers | When is the destructor called? Copy or move? |
| **Go** | **Goroutines & channels**; `defer`; **implicit interfaces**; errors as values; zero values; slices vs arrays; `context`; one `for` loop; no inheritance; no exceptions; capitalization exports; `gofmt` | What happens to the goroutine if I forget to wait for it? Is this slice sharing memory? |
| **Rust** | **Ownership, borrowing, lifetimes**; `Option`/`Result`; traits; `match` exhaustiveness; `mut` explicitness; no null; no GC; macros; `unsafe`; cargo; pattern matching; shadowing | Who owns this value? Is this a move or a copy? Why does the borrow checker reject this? |
| **Kotlin** | **Null safety** (`T?`), `val/var`, data classes, extension functions, **coroutines**, sealed classes, `when`, scope functions (`let apply also run`), companion objects | Is this nullable? Which scope function fits? |
| **Swift** | **Optionals**, value types (struct) vs classes, protocols & extensions, ARC & retain cycles (`weak`), `guard`, enums with associated values, property wrappers, actors | Is it a copy or a reference? Could this create a retain cycle? |
| **PHP** | Request-per-process model; `$` variables; arrays as ordered maps; loose comparison rules; superglobals (`$_GET`); traits; magic methods; Composer | How does state live between requests? |
| **Ruby** | **Blocks, procs, lambdas**; everything is an object; open classes (monkey patching); `method_missing`; mixins (modules); symbols; implicit returns; metaprogramming | What is a block and who yields to it? |
| **SQL** *(not general-purpose, but useful to compare)* | Declarative sets, NULL three-valued logic, joins, transactions | What does `NULL = NULL` return? |

**Meta-question:** *Which of the concepts above does my new language share with one I already know?* Learn by mapping: "Promise" ~ Python `Future/awaitable` ~ C# `Task` ~ Java `CompletableFuture` ~ Rust `Future`; "dunder methods" ~ Java `toString/equals` overrides ~ Rust trait impls ~ C# operator overloads; "decorator" ~ Java annotation + proxy ~ JS higher-order function.

---

## 22. Standard library and I/O

**Questions**
- [ ] How do I read/write **console**, **files** (text/binary), **environment variables**, **command-line args**?
- [ ] **JSON/XML/CSV/YAML** parsing and serialization built in?
- [ ] **Date/time and time zones** (which type? mutable? UTC handling?).
- [ ] **Math, random numbers** (secure vs non-secure), **big numbers/decimals**.
- [ ] **Networking/HTTP**: client and server in the standard library?
- [ ] **Regex**, **logging**, **testing**, **hashing/crypto** built-ins.
- [ ] **Collections/algorithms/sorting** helpers.
- [ ] **Process/OS** interaction, **paths**, **filesystem**.
- [ ] **Resource cleanup** patterns for files and sockets.

---

## 23. Tooling and ecosystem

**Questions**
- [ ] **Install & version management** (nvm, pyenv/uv, SDKMAN, rustup, gvm).
- [ ] **Package manager**, **build tool**, **task runner**.
- [ ] **Formatter** (Prettier, Black/Ruff, gofmt, rustfmt, clang-format), **linter**, **type checker**, **static analyzer**.
- [ ] **Debugger**, **REPL**, **profiler**, **memory tools**.
- [ ] **Test framework** and conventions (file names, assertions, mocks, coverage).
- [ ] **Documentation** tool and doc-comment syntax.
- [ ] Which **IDE/LSP** gives the best support?
- [ ] What are the **top frameworks** for web, data, mobile, systems?
- [ ] **Deployment**: single binary, container, runtime needed?
- [ ] **Community conventions**: style guide, idioms, "the X way".
- [ ] **Release cadence & LTS**: how long is a version supported?

---

## 24. Gotchas, performance and security model

**Questions**
- [ ] What are the **top 10 beginner gotchas** for this language? (search "X gotchas / wats / pitfalls")
- [ ] What **undefined or implementation-defined behavior** exists?
- [ ] What is the **performance model**: cost of allocation, string concatenation, copying, boxing, method calls, reflection, GC pauses?
- [ ] What **big-O** do built-in collections have?
- [ ] How do I **profile** and **benchmark** correctly (warm-up, JIT)?
- [ ] **Security pitfalls**: injection, unsafe deserialization (`pickle`, Java serialization), `eval`, buffer overflows, prototype pollution (JS), integer overflow, uninitialized memory, path traversal, regex DoS, supply-chain risk.
- [ ] **Immutability** and **thread-safety** guarantees.
- [ ] **Backward compatibility** culture (does old code keep working?).
- [ ] Is there a **safe vs unsafe** subset (Rust `unsafe`, C# `unsafe`, Go `unsafe`)?

---

## 25. Experiments to run in your first week

Write each as a 5-15 line program. Save them as your personal "language fingerprint".

| # | Experiment | What it reveals |
|---|---|---|
| 1 | Hello World + read input + print formatted values | toolchain, I/O, interpolation |
| 2 | Declare variables of every primitive type; print type and default value | types, defaults, inference |
| 3 | Try to re-assign a constant; mutate a constant list/object | const/final/val semantics |
| 4 | Assign `b = a` for an int and for a list; mutate `b` | value vs reference semantics |
| 5 | Write a function that mutates its parameter, and another that re-assigns it | parameter passing |
| 6 | Add 1 to the max integer; compute `0.1 + 0.2`; divide by zero (int and float) | overflow, float, errors |
| 7 | `"5" + 5`, `"5" * 2`, `1 == "1"`, `0 == false`, `null == 0` | coercion & equality rules |
| 8 | Compare two equal lists/objects/strings with each equality operator | value vs identity |
| 9 | Declare a variable inside `if`/`for` and use it outside; shadow a variable; use before declaration | scope & hoisting |
| 10 | Closure counter; closures created in a loop | closure capture |
| 11 | Every loop form: sum 1..10, iterate a map, loop with index, reverse, step 2, nested break | loops |
| 12 | `if/else if/else`, `switch/match` with fall-through test, ternary, truthiness table | conditionals |
| 13 | A class/struct with constructor, a method, a private field, a getter; then try to access the private field from outside | OOP & visibility |
| 14 | Override the string representation and equality of your type; put it in a set/map and as a map key | special methods / protocols |
| 15 | Throw/raise an error, catch it, always-run cleanup; call a function that fails and handle its error | error model |
| 16 | Run two tasks "at the same time" with the language's async/threading tool; make one slow; wait for both; handle a failure | concurrency model |
| 17 | Split code into two files/modules and import | module system |
| 18 | Install one third-party package and use it; pin its version | dependency tooling |
| 19 | Write a unit test for one function | test framework |
| 20 | Read the "gotchas" article for this language and reproduce 3 of them | unique concepts |

---

## 26. Fill-in template for a new language

Copy this into a new note and fill it as you learn.

```markdown
# <Language> learning notes (version: ____)

## Big picture
- Execution model (compiled / VM / interpreted / JIT):
- Static vs dynamic typing; strong vs weak:
- Memory management:
- Paradigm(s):
- Entry point and how to run:

## Variables
- Declaration keywords and meaning (mutable / immutable / constant):
- Default/zero values; uninitialized behavior:
- Shadowing / redeclaration rules:

## Types
| Type | Size/range | Mutable? | Default | Literal syntax |
|---|---|---|---|---|
| int | | | | |
| float | | | | |
| bool | | | | |
| string | | | | |
| null/none | | | | |
| list/array | | | | |
| map/dict | | | | |
| set | | | | |
| tuple/struct | | | | |

## Memory/value behavior
- `b = a` for primitives:
- `b = a` for collections/objects:
- Parameter passing:
- Copy (shallow/deep) how-to:
- Memory freed by:

## Scope
- Scope levels:
- Block scope? Hoisting? Closures capture how?
- global/nonlocal equivalents:

## Conversion
- Implicit conversions:
- String <-> number:
- Failure behavior:
- Runtime type check:

## Equality & ordering
- Value equality:
- Identity equality:
- Per-type surprises (float NaN, strings, collections, null):
- Custom equality/hash/ordering:

## Operators
- Division / modulo rules; power; logical (short-circuit returns?); null-handling ops:

## Conditionals
- if/else syntax; switch/match; fall-through; ternary; truthiness:

## Loops (count them!)
- Kinds available:
- Collection iteration; map order; index/step/reverse:
- break/continue/labels/else:
- Loop-variable scoping:

## Functions
- Declaration; defaults; named args; variadic; multiple returns:
- Overloading? First-class? Closures? Generics?

## OOP
- Class/struct/trait model; constructor; this/self:
- Inheritance/interfaces; special methods (dunder/toString/etc.):
- Visibility (public/private/protected) and enforcement:

## Errors
- Model (exceptions/results/panic); cleanup; custom errors:

## Concurrency
- Model; async syntax; Promise/Future/Task equivalent; locks/channels:

## Modules & tooling
- Imports/exports; package manager; build; test; formatter; linter; debugger:

## Unique concepts (the "wat" list)
1.
2.
3.

## Gotchas I hit
-
```

---

## 27. Master checklist (copy/paste)

Use this as the one-page version. Every line is a question to answer for a new language.

**Identity**
- Compiled / interpreted / VM? Static / dynamic? Strong / weak? GC / manual / ownership? Entry point? REPL?

**Variables & types**
- Declaration keywords? Inference? Default values? Re-assign vs mutate? Constants? Shadowing?
- Primitive types, sizes, overflow, float behavior, decimals/big ints, strings (mutable? encoding?), null/none, bool truthiness?

**Memory**
- Stack/heap? Copy vs reference on assignment? Parameter passing? Immutable types? Shallow/deep copy? Who frees memory? Leaks/dangling pointers?

**Scope**
- Global/module/function/block/class? Hoisting? Closures? Loop-variable capture? global/nonlocal keywords?

**Conversion & comparison**
- Implicit vs explicit casts? String<->number? Failure behavior? Runtime type check?
- `==` vs strict vs identity? Per-type equality (number, float/NaN, string, list, map, object, null, enum)? Ordering/sorting? Custom equals+hash?

**Control flow**
- if/else/elif; switch/match (fall-through? exhaustive?); ternary; pattern matching; short-circuit; null-handling ops.
- Loop kinds (for, while, do-while, for-each, range, infinite, labels, comprehension); iteration order; mutate-while-iterating; break/continue/else.

**Functions**
- Syntax; defaults; named/variadic args; multiple returns; overloading; first-class; lambdas/closures; recursion limits; generics; hoisting; generators/async.

**OOP & structure**
- Class model (class/prototype/struct+trait); constructor; this/self; inheritance (single/multiple); interfaces/traits/protocols/mixins; abstract/final/sealed; static; enums; records/data classes.
- Special methods (dunder / toString / equals / hashCode / operators / iteration / context managers).
- Access modifiers (public/private/protected/internal), defaults, enforcement.

**Errors & concurrency**
- Exceptions vs result values vs panic; cleanup (`finally`/`defer`/`with`/RAII); custom errors; stack traces.
- Threads/event loop/goroutines/coroutines; async/await; Promise/Future/Task; locks/channels; races/deadlocks; cancel/timeouts; CPU vs I/O work.

**Ecosystem**
- Modules/imports/exports; package manager + lock file; project layout; stdlib highlights (files, JSON, time, regex, HTTP, logging); test framework; formatter/linter/debugger; docs style; release/LTS policy.

**Language personality**
- Top 5 unique concepts? Top 10 gotchas? Idiomatic style ("the X way")? Performance model? Security pitfalls? What is it *best* and *worst* at?

---

*Tip: after finishing this for your second or third language, you'll notice the questions answer themselves faster, because you start recognizing the same design choices in new clothes.*