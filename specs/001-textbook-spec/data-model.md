# Data Model: Physical AI & Humanoid Robotics Textbook

## Entity: Module
- **name**: string (required) - The name of the module (e.g., "ROS 2", "Digital Twin", "NVIDIA Isaac", "Vision-Language-Action")
- **description**: string (required) - Brief overview of the module's content and objectives
- **duration**: integer (required) - Estimated duration in weeks for the module
- **prerequisites**: array of strings - List of prerequisite knowledge or modules
- **learning_outcomes**: array of strings (required) - Specific learning outcomes students should achieve
- **lessons**: array of Lesson references - List of lessons in this module
- **validation_rules**: 
  - name must be 2-50 characters
  - duration must be between 1-4 weeks
  - learning_outcomes must have at least 1 item

## Entity: Lesson
- **title**: string (required) - The title of the lesson
- **module**: Module reference (required) - The module this lesson belongs to
- **sequence**: integer (required) - The order of this lesson within the module
- **objectives**: array of strings (required) - What students will learn in this lesson
- **content**: string (required) - The main content of the lesson in Markdown format
- **examples**: array of Example references - Code or conceptual examples
- **exercises**: array of Exercise references - Practice problems for students
- **duration_minutes**: integer - Estimated time to complete the lesson
- **validation_rules**:
  - title must be 5-100 characters
  - sequence must be positive integer
  - content must not be empty

## Entity: Example
- **title**: string (required) - Brief description of the example
- **lesson**: Lesson reference (required) - The lesson this example belongs to
- **code**: string - The example code in the appropriate language (Python, C++, etc.)
- **explanation**: string (required) - Explanation of what the example demonstrates
- **language**: string - Programming language used (e.g., "python", "cpp", "bash")
- **simulation**: boolean - Whether this example is for simulation (Gazebo/Unity)
- **validation_rules**:
  - title must be 5-100 characters
  - either code or explanation must be present

## Entity: Exercise
- **title**: string (required) - Brief description of the exercise
- **lesson**: Lesson reference (required) - The lesson this exercise belongs to
- **description**: string (required) - Detailed description of the exercise
- **difficulty**: enum ("easy", "medium", "hard") - How challenging the exercise is
- **expected_outcome**: string - What the student should produce or demonstrate
- **hints**: array of strings - Optional hints for the student
- **solution**: string - The solution or suggested approach
- **validation_rules**:
  - title must be 5-100 characters
  - difficulty must be one of the allowed values

## Entity: Reference
- **title**: string (required) - The title of the reference material
- **url**: string - URL link to the reference
- **type**: enum ("paper", "documentation", "tutorial", "video") - The type of reference
- **authors**: array of strings - List of authors if applicable
- **publication_date**: string (ISO date format) - When the reference was published
- **peer_reviewed**: boolean - Whether this is from a peer-reviewed source
- **related_entities**: array of references - What content this reference is related to
- **validation_rules**:
  - peer_reviewed must be true for academic rigor requirement
  - at least 50% of references for each module must be peer_reviewed

## Entity: HardwareComponent
- **name**: string (required) - Name of the hardware component
- **type**: string (required) - Type of component (e.g. "sensor", "actuator", "computing")
- **specifications**: object - Key technical specifications of the component
- **use_case**: string - How this component is used in robotics
- **safety_considerations**: array of strings - Safety requirements and warnings
- **validation_rules**:
  - all specifications must be verified against real-world hardware (not hallucinated)

## Entity: SimulationEnvironment
- **name**: string (required) - Name of the simulation environment (e.g. "Gazebo", "Unity")
- **purpose**: string (required) - What this environment is used for
- **components**: array of HardwareComponent references - Components that can be simulated
- **validations**: array of strings - How simulation results are validated against real-world behavior
- **validation_rules**:
  - all simulations must be validated against real-world physics constraints

## Relationships:
- Module contains many Lessons
- Lesson contains many Examples
- Lesson contains many Exercises
- Exercise may reference many Examples
- Module may reference many References
- Lesson may reference many References
- Module may include many HardwareComponents
- Module may use many SimulationEnvironments
- SimulationEnvironment includes many HardwareComponents