# Formal Ontology Concepts Implemented in Python
# A lightweight formal ontology model.

from abc import ABC
from datetime import datetime


class Entity(ABC):
    """Base class for anything that exists."""

    def __init__(self, name: str):
        self.name = name

    def __repr__(self):
        return f"{self.__class__.__name__}({self.name})"


class General(Entity):
    """Represents something broad or universal."""
    pass


class Formal(Entity):
    """Represents something defined by rules or structure."""
    pass


class Ontology(Formal):
    """A structured system of entities and relationships."""

    def __init__(self, name: str):
        super().__init__(name)
        self.entities = []

    def add_entity(self, entity: Entity):
        self.entities.append(entity)


class Set(Entity):
    """A collection of distinct entities."""

    def __init__(self, name: str, items=None):
        super().__init__(name)
        self.items = items if items else []

    def add(self, item):
        self.items.append(item)


class Item(Entity):
    """A single unit in a collection."""
    pass


class Individual(Item):
    """A distinct, identifiable entity."""
    pass


class Category(Set):
    """Groups entities with shared characteristics."""
    pass


class Abstract(Entity):
    """Non-physical concepts or ideas."""
    pass


class Concrete(Entity):
    """Physical, tangible entities."""
    pass


class Spacetime(Abstract):
    """Represents space and time as a framework."""

    def __init__(self, location: str, timestamp: datetime):
        super().__init__("Spacetime")
        self.location = location
        self.timestamp = timestamp


class Relator(Entity):
    """Defines a relationship between entities."""

    def __init__(self, name: str, source: Entity, target: Entity):
        super().__init__(name)
        self.source = source
        self.target = target

    def describe(self):
        return f"{self.source.name} -> {self.name} -> {self.target.name}"


class Property(Abstract):
    """Represents an attribute of an entity."""

    def __init__(self, name: str, value):
        super().__init__(name)
        self.value = value


class Occurrent(Entity):
    """Something that unfolds over time."""

    def __init__(self, name: str, start: datetime, end: datetime):
        super().__init__(name)
        self.start = start
        self.end = end

    def duration(self):
        return self.end - self.start


class Presential(Entity):
    """Something existing at a specific instant."""

    def __init__(self, name: str, instant: datetime):
        super().__init__(name)
        self.instant = instant


# Example usage
if __name__ == "__main__":

    # Individuals and concrete entities
    alice = Individual("Alice")
    book = Concrete("Book")

    # Properties
    color = Property("Color", "Blue")

    # Categories and sets
    people = Category("People")
    people.add(alice)

    # Relations
    ownership = Relator("owns", alice, book)

    # Events and temporal concepts
    meeting = Occurrent(
        "Meeting",
        datetime(2026, 5, 9, 10, 0),
        datetime(2026, 5, 9, 11, 0)
    )

    now = Presential("CurrentMoment", datetime.now())

    # Ontology container
    ontology = Ontology("ExampleOntology")
    ontology.add_entity(alice)
    ontology.add_entity(book)
    ontology.add_entity(meeting)

    # Output
    print("Ontology Entities:")
    for entity in ontology.entities:
        print(" -", entity)

    print("\nRelation:")
    print(ownership.describe())

    print("\nMeeting Duration:")
    print(meeting.duration())

    print("\nProperty:")
    print(f"{book.name} has property {color.name} = {color.value}")
