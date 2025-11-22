# ☕ Coffee Shop Domain Model

A Python OOP domain modeling project for a Coffee Shop scenario. Built as part of Moringa Phase 3 assessments.

## 📖 Project Overview

This project models a simple Coffee Shop system with three main entities:

- **Customer**
- **Coffee**
- **Order**

The relationships are:

- A `Customer` can place many `Orders`.
- A `Coffee` can have many `Orders`.
- An `Order` belongs to one `Customer` and one `Coffee`.

## 📝 Features

- Initialize `Customer`, `Coffee`, and `Order` objects with proper validation.
- Methods for:
  - Tracking customer orders
  - Listing coffee orders
  - Counting coffee popularity
  - Calculating average price for a coffee
  - Finding the customer who spent most on a given coffee
- Data validation for:
  - Customer name (1-15 characters)
  - Coffee name (3+ characters)
  - Order price (1.0 to 10.0)

## 🔧 Installation

1. Clone the repository:
   ```bash
   git clone git@github.com:yourusername/coffee_shop.git
   cd coffee_shop
