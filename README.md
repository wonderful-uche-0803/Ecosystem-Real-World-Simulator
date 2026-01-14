# Ecosystem-Real-World-Simulator
An Ecosystem Real World Simulation with Python
# OOP Ecosystem Simulation

This project is a simple simulation of a tiny ecosystem built in Python using Object-Oriented Programming (OOP) principles.

---

## What’s in the project

- **Organism**: Base class for everything alive. Gives a name and energy, defines move, eat, and act.
- **Plant**: Stays in place, gains energy from sunlight.
- **Animal**: Base class for all animals (Prey and Predator), can move and lose energy.
- **Prey**: Eats plants to survive.
- **Predator**: Hunts prey to survive.
- **World**: Holds all organisms, controls simulation steps, and manages who exists.

---

## OOP Concepts Demonstrated

- **Encapsulation**: Each class controls its own data (energy, name).
- **Inheritance**: Prey and Predator inherit from Animal, Animal inherits from Organism.
- **Polymorphism**: The `act()` method is called on all organisms without the world knowing their type; each acts differently.
- **Abstraction**: The world and organisms interact via common interfaces (`act`, `get_entities`) without knowing internal details.

---

## How to Run

1. Make sure you have Python installed.
2. Run the simulation:
```bash
python main.py
