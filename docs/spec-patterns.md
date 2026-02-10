### 8.1 Patterns

When considering a strategy/solution, consider the follow patters when the positives outweigh the overhead:

#### 8.1.1 Builder Pattern
    Pros:
      - objects created via a Builder method or class are considered valid, and do not need to be sanity checked by any other classes in the system.
    When to use:
      - when other code would need to verify the integrity of the inital state of data
      - when data is sourced from external, unreliable sources
      - tests that require valid objects and the test can be simplified and made more maintainable by delegating the need to know how to build a valid object (the rules of which change as the app is maintained)

  Example of when to use:
    - A data object with defaults and internal logic that most other parts of the program doesn't need to know about.
  Example of when NOT to use:
    - A very simple data object that is used by only one classes (the other classes can be made responsible for the object's state)
