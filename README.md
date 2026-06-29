# Interactive Cashier System (OOP Final Project)

This program is an interactive console-based cashier application designed using **Object-Oriented Programming (OOP)** concepts in Python.

It demonstrates how shopping transactions are simulated using different payment methods by leveraging OOP pillars such as **Abstraction**, **Inheritance**, and **Polymorphism**.

---

## Key Features

1. **Interactive Shopping Input**: Prompts the user to enter the total shopping amount with number input validation.
2. **Payment Method Options**:
   - **Credit Card**: Simulates a credit card payment that deducts the balance along with an additional merchant admin fee of Rp2,500. Includes card number validation (minimum 12 digits).
   - **QRIS**: Simulates a cashless payment using a dynamic QRIS code equipped with a random unique transaction ID without admin fees.
3. **Real-time Transaction Simulation**: Interactive bank and e-wallet authorization simulation via the console terminal.

---

## OOP Concepts Applied

The program is designed in compliance with major OOP principles:

### 1. Abstraction
Implemented on the abstract class [Payment](file:///c:/Users/rafia/Documents/Belajar_Program/belajar_python/OOP_FinalProject/utama.py#L7) using Python's built-in `abc` (`Abstract Base Class`) module.
- The [Payment](file:///c:/Users/rafia/Documents/Belajar_Program/belajar_python/OOP_FinalProject/utama.py#L7) class defines the common blueprint for all types of payment methods.
- It has an abstract method `@abstractmethod def proses_pembayaran(self) -> bool` which must be implemented by any subclass.
- It provides a concrete method `tampilkan_total()` to format and display the total bill in Indonesian Rupiah (Rp).

### 2. Inheritance
Inheritance is used so that child classes can inherit data structures and behaviors from their parent class.
- The [KartuKredit](file:///c:/Users/rafia/Documents/Belajar_Program/belajar_python/OOP_FinalProject/utama.py#L28) and [QRIS](file:///c:/Users/rafia/Documents/Belajar_Program/belajar_python/OOP_FinalProject/utama.py#L60) classes inherit the `jumlah` attribute and the `tampilkan_total()` method from the [Payment](file:///c:/Users/rafia/Documents/Belajar_Program/belajar_python/OOP_FinalProject/utama.py#L7) class using `super().__init__(jumlah)`.

### 3. Polymorphism
Polymorphism allows objects of different classes to be accessed through the same interface.
- Both [KartuKredit](file:///c:/Users/rafia/Documents/Belajar_Program/belajar_python/OOP_FinalProject/utama.py#L28) and [QRIS](file:///c:/Users/rafia/Documents/Belajar_Program/belajar_python/OOP_FinalProject/utama.py#L60) override the `proses_pembayaran()` method.
- In the main function `jalankan_kasir()`, the payment object is called polymorphically:
  ```python
  objek_pembayaran.tampilkan_total()
  sukses = objek_pembayaran.proses_pembayaran()
  ```
  The main part of the program does not need to know which payment method was chosen; it only needs to call the same method, and Python will dynamically execute the correct logic at runtime.

---

## File Structure

```text
OOP_FinalProject/
│
├── utama.py       # Main source code of the cashier program
└── README.md      # Project documentation (this file)
```

---

## How to Run the Program

### Prerequisites
Make sure you have **Python 3.x** installed on your system.

### Steps
1. Open Terminal or Command Prompt in this project directory.
2. Run the following command:
   ```bash
   python utama.py
   ```
3. Follow the interactive prompts displayed in the console to test the payment process.
