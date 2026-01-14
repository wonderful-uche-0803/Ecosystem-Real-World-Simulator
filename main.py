import random

# ===============================
# BASE CLASS: ORGANISM
# ===============================
class Organism:
    """
    This is the core of life in our world.
    Everything that is alive comes from this class.
    
    Responsibilities:
    - Give all living things a name and energy
    - Make sure all organisms can move, eat, and act
    - Provide a common interface so the world can interact with them

    Note:
    - Organism itself doesn’t know about other organisms
    - It doesn’t control the world
    """
    def __init__(self, name):
        self.name = name
        self.energy = 10  # energy is like life points

    def move(self):
        """
        Moving costs energy and behaves differently for each type.
        Must be implemented in child classes.
        """
        raise NotImplementedError

    def eat(self, world):
        """
        Eating is different for every organism.
        Plants get energy from sunlight, animals eat other things.
        Must be implemented in child classes.
        """
        raise NotImplementedError

    def act(self, world):
        """
        This is the magic of polymorphism.
        World just calls act() without knowing what type the organism is.
        Each organism acts in its own way.
        """
        self.move()
        self.eat(world)


# ===============================
# PLANT
# ===============================
class Plant(Organism):
    """
    Plants don’t move. They just grow and make food.
    """
    def move(self):
        print(f"{self.name} stays rooted.")  # Plants don’t walk

    def eat(self, world):
        print(f"{self.name} makes food from sunlight.")  # Photosynthesis!
        self.energy += 2  # Plants gain energy slowly


# ===============================
# ANIMAL BASE (needed for Prey/Predator)
# ===============================
class Animal(Organism):
    """
    Base class for all animals.
    They can move and lose energy when moving.
    """
    def move(self):
        print(f"{self.name} moves around.")
        self.energy -= 1  # Moving costs energy


# ===============================
# PREY
# ===============================
class Prey(Animal):
    """
    Prey eat plants to survive.
    """
    def eat(self, world):
        plants = world.get_entities(Plant)  # Ask the world: where are the plants?

        if plants:
            plant = random.choice(plants)
            print(f"{self.name} eats {plant.name}")  # Nom nom!
            world.remove_entity(plant)  # Remove the eaten plant
            self.energy += 3
        else:
            print(f"{self.name} found no plants.")


# ===============================
# PREDATOR
# ===============================
class Predator(Animal):
    """
    Predators eat prey to survive.
    """
    def eat(self, world):
        prey_list = world.get_entities(Prey)  # Look for prey in the world

        if prey_list:
            prey = random.choice(prey_list)
            print(f"{self.name} hunts {prey.name}")  # Predator action!
            world.remove_entity(prey)  # Prey is gone
            self.energy += 5
        else:
            print(f"{self.name} found no prey.")


# ===============================
# WORLD
# ===============================
class World:
    """
    The world owns everything.
    It decides who exists and who disappears.
    Controls the simulation loop.
    """
    def __init__(self):
        self.entities = []

    def add_entity(self, entity):
        self.entities.append(entity)  # Put something alive in the world

    def remove_entity(self, entity):
        self.entities.remove(entity)  # Remove from world when eaten or dead

    def get_entities(self, entity_type):
        """
        Organisms can ask the world:
        "Give me all entities of this type."
        They don’t care how the world stores them.
        """
        return [e for e in self.entities if isinstance(e, entity_type)]

    def simulate_step(self):
        """
        Run one step of the simulation.
        Make each organism act once.
        Copy the list so removals don’t break the loop.
        """
        print("\n--- World Step ---")
        for entity in self.entities[:]:
            entity.act(self)


# ===============================
# RUNNING THE SIMULATION
# ===============================
world = World()

# Add some plants
world.add_entity(Plant("Grass"))
world.add_entity(Plant("Bush"))

# Add some animals
world.add_entity(Prey("Deer"))
world.add_entity(Predator("Lion"))

# Run the simulation for 3 steps
for _ in range(3):
    world.simulate_step()
