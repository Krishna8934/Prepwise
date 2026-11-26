"""
Company-Specific Cheatsheet Knowledge Base for Prepwise.
Contains exhaustive, curated preparation guides, round blueprints, frequently asked questions,
model answers, behavioral STAR frameworks, and last-minute cheat codes for top recruiters.
"""

from typing import Dict, Any, List

COMPANY_CHEATSHEETS: Dict[str, Dict[str, Any]] = {
    "TCS": {
        "company": "TCS",
        "fullName": "Tata Consultancy Services",
        "tagline": "India's largest IT tech recruiter — NQT, Digital & Prime Tracks",
        "badge": "TCS NQT / Digital / Prime Track",
        "brandColor": "#0284c7",
        "accentGradient": "from-sky-500 to-blue-700",
        "hiringTracks": [
            {"name": "Ninja / Foundation", "package": "3.36 - 3.6 LPA", "focus": "Aptitude, basic coding & core CS"},
            {"name": "Digital", "package": "7.0 - 7.5 LPA", "focus": "Medium DSA, advanced SQL, OOP design & clean code"},
            {"name": "Prime", "package": "9.0 - 11.5 LPA", "focus": "Hard DSA, system architecture, cloud & AI/ML fundamentals"}
        ],
        "overview": "TCS values solid Object-Oriented fundamentals, procedural vs OOP clarity, relational database SQL queries, textbook-accurate definitions, and high willingness to relocate and adapt to client enterprise technology stacks.",
        "selectionRounds": [
            {
                "round": "Round 1",
                "title": "TCS NQT Online Assessment",
                "duration": "120 mins",
                "format": "Cognitive + Advanced Coding (2 Questions)",
                "topics": ["Numerical & Verbal Ability", "Reasoning Logic", "Coding Q1 (Easy - Arrays/Strings)", "Coding Q2 (Medium - Matrix/Math/DSA)"],
                "cutoffTip": "Ninja needs 65%+ cognitive and 1 coding question passing. Digital/Prime requires both coding questions with 100% test cases within time limit."
            },
            {
                "round": "Round 2",
                "title": "Technical Interview (TR)",
                "duration": "30 - 45 mins",
                "format": "1-on-1 or Panel Video Interview",
                "topics": ["OOP 4 Pillars (deep-dive)", "DBMS (Normalization 1NF-3NF, SQL Joins)", "Operating Systems basics", "Resume project individual contribution"],
                "cutoffTip": "Expect interviewers to ask you to write SQL queries or dry-run code on a notepad or shared screen. Know your resume project's database schema by heart."
            },
            {
                "round": "Round 3",
                "title": "Managerial (MR) & HR Interview",
                "duration": "20 - 30 mins",
                "format": "Combined or Sequential Panel",
                "topics": ["Night shifts & 24/7 client rotations", "Relocation across Indian delivery centres", "Handling team disagreements", "5-year career roadmap"],
                "cutoffTip": "Never say 'No' to relocation, night shifts, or learning non-preferred programming languages (e.g., COBOL, PL/SQL, Java Spring)."
            }
        ],
        "coreTopicsChecklist": [
            {
                "category": "Object-Oriented Programming (OOP)",
                "items": [
                    "4 Pillars: Polymorphism, Inheritance, Encapsulation, Abstraction",
                    "Method Overloading vs Overriding (Compile-time vs Runtime)",
                    "Abstract Class vs Interface (Default methods, multiple inheritance)",
                    "Static variables, methods, and memory allocation in Heap vs Stack",
                    "Access specifiers: Private, Default, Protected, Public"
                ]
            },
            {
                "category": "DBMS & SQL",
                "items": [
                    "Database Normalization: 1NF, 2NF, 3NF, BCNF with real tables",
                    "WHERE clause vs HAVING clause (Filtering before vs after aggregation)",
                    "INNER JOIN, LEFT JOIN, RIGHT JOIN, FULL OUTER JOIN syntax",
                    "Find 2nd Highest Salary query (subquery and DENSE_RANK)",
                    "ACID Properties: Atomicity, Consistency, Isolation, Durability",
                    "Primary Key vs Unique Key vs Candidate Key"
                ]
            },
            {
                "category": "Data Structures & Algorithms",
                "items": [
                    "Reverse a string and check for Palindrome (in-place)",
                    "Detect loop in a Singly Linked List (Floyd's Cycle-Finding Algorithm)",
                    "Stack vs Queue implementation and real-world use cases",
                    "Binary Search time complexity (O(log n)) and dry run",
                    "Bubble Sort vs Quick Sort vs Merge Sort time/space complexities"
                ]
            },
            {
                "category": "OS & Computer Networks",
                "items": [
                    "Process vs Thread (Address space, context switching overhead)",
                    "Deadlock 4 Coffman conditions and prevention methods",
                    "TCP 3-way handshake vs UDP speed trade-off",
                    "What happens when you type google.com into your browser?"
                ]
            }
        ],
        "frequentQuestions": [
            {
                "id": "tcs-q1",
                "question": "What is the key difference between Method Overloading and Method Overriding? Can you override a private or static method?",
                "category": "Core CS / OOP",
                "frequency": "Asked in 90%+ TCS Technical Rounds",
                "difficulty": "Medium",
                "interviewerExpectation": "Looking for clear distinction between compile-time (static) polymorphism vs runtime (dynamic) polymorphism, method signatures, and JVM mechanics.",
                "modelAnswer": "Method Overloading occurs within the same class where multiple methods share the same name but have different parameter lists (different number of arguments or different types). It is resolved at compile-time (static polymorphism). Return type alone cannot distinguish overloaded methods.\n\nMethod Overriding occurs between a parent class and a child subclass where the child provides a specific implementation of a method already declared in its parent with the exact same name, return type, and parameter list. It is resolved at runtime (dynamic polymorphism) using dynamic method dispatch.\n\nRegarding private and static methods: No, you cannot override them. Private methods are not inherited by child classes, so they are not visible for overriding. Static methods belong to the class rather than instances; redefining a static method in a subclass is called 'Method Hiding', not overriding.",
                "keyBulletPoints": [
                    "Overloading: Same class, same name, different parameters (Compile-time).",
                    "Overriding: Parent-child classes, same name, identical parameters (Runtime).",
                    "Private methods: Not inherited, cannot be overridden.",
                    "Static methods: Class-bound; redefining them causes Method Hiding, not overriding."
                ],
                "commonPitfalls": [
                    "Claiming that changing only the return type creates an overloaded method (causes compile error).",
                    "Failing to mention why static methods cannot be overridden (class-level binding)."
                ],
                "followUpQuestions": [
                    "How does the JVM determine which overridden method to call at runtime (Virtual Method Table / vtable)?",
                    "Can you overload the main() method in Java or C++? (Yes, but the entrypoint signature remains unchanged)."
                ]
            },
            {
                "id": "tcs-q2",
                "question": "Explain Database Normalization: 1NF, 2NF, 3NF, and BCNF with a realistic example.",
                "category": "DBMS & SQL",
                "frequency": "Asked in 85%+ TCS Technical Rounds",
                "difficulty": "Medium",
                "interviewerExpectation": "Candidate should explain why we normalize (reduce data redundancy, prevent insertion/update/deletion anomalies) and clearly define the constraints for each normal form.",
                "modelAnswer": "Normalization is the process of organizing database tables to minimize redundancy and eliminate insertion, update, and deletion anomalies.\n\n1. First Normal Form (1NF): Each column must contain atomic (indivisible) values, and each record must be unique. No repeating groups or arrays stored in a single cell.\n2. Second Normal Form (2NF): Table must be in 1NF AND have no partial dependency — every non-prime attribute must be fully functionally dependent on the entire composite primary key.\n3. Third Normal Form (3NF): Table must be in 2NF AND have no transitive dependency — non-prime attributes must depend solely on the primary key, not on another non-prime attribute (X -> Y -> Z).\n4. Boyce-Codd Normal Form (BCNF): A stricter version of 3NF. For every functional dependency X -> Y, X must be a super key.",
                "keyBulletPoints": [
                    "1NF: Atomic values only, no comma-separated arrays.",
                    "2NF: In 1NF + No partial dependencies on composite keys.",
                    "3NF: In 2NF + No transitive dependencies (no non-key depending on another non-key).",
                    "BCNF: In 3NF + Every determinant is a candidate/super key."
                ],
                "commonPitfalls": [
                    "Giving abstract definitions without explaining what partial or transitive dependencies mean in practice.",
                    "Forgetting that 2NF is only relevant when the primary key is a composite key."
                ],
                "followUpQuestions": [
                    "When would you intentionally denormalize a database? (Read-heavy OLAP systems, reducing expensive joins).",
                    "Write a query to find the 2nd highest salary from an Employee table."
                ]
            },
            {
                "id": "tcs-q3",
                "question": "What is the difference between WHERE clause and HAVING clause in SQL? Write an example query demonstrating both.",
                "category": "DBMS & SQL",
                "frequency": "Asked in 80%+ TCS Technical Rounds",
                "difficulty": "Easy",
                "interviewerExpectation": "Clear understanding of SQL query execution lifecycle: WHERE filters individual row records before aggregation; HAVING filters aggregated groups after GROUP BY.",
                "modelAnswer": "The WHERE clause filters individual rows before any grouping or aggregation takes place. It cannot use aggregate functions like COUNT(), SUM(), or AVG() directly in its condition.\n\nThe HAVING clause filters groups of rows after the GROUP BY clause has aggregated them. It is specifically designed to apply conditions to aggregate results.\n\nExample:\nSELECT department_id, COUNT(*) AS employee_count, AVG(salary) AS avg_sal\nFROM employees\nWHERE status = 'Active' -- filters individual rows first\nGROUP BY department_id\nHAVING AVG(salary) > 60000; -- filters aggregated department groups",
                "keyBulletPoints": [
                    "WHERE: Row-level filter, executed before GROUP BY, cannot use aggregate functions.",
                    "HAVING: Group-level filter, executed after GROUP BY, works with aggregate functions.",
                    "WHERE and HAVING can both be used in the same query."
                ],
                "commonPitfalls": [
                    "Saying HAVING can only be used with GROUP BY (it can technically exist without GROUP BY, but operates on table-wide aggregate).",
                    "Attempting to put aggregate functions inside WHERE (syntax error)."
                ],
                "followUpQuestions": [
                    "What is the logical order of SQL execution? (FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY -> LIMIT)."
                ]
            },
            {
                "id": "tcs-q4",
                "question": "What is Floyd's Cycle-Finding Algorithm (Hare & Tortoise) and how do you find the starting node of the loop in a Linked List?",
                "category": "Data Structures",
                "frequency": "Popular in TCS Digital & Prime Rounds",
                "difficulty": "Medium",
                "interviewerExpectation": "Explain the two-pointer approach, time/space complexity O(N) time and O(1) auxiliary space, and mathematical proof of why resetting one pointer to head locates the cycle entrance.",
                "modelAnswer": "Floyd's Cycle-Finding Algorithm uses two pointers moving at different speeds: a slow pointer moving 1 step at a time, and a fast pointer moving 2 steps at a time.\n\n1. Detection: If fast reaches null, there is no cycle. If slow and fast meet at any node, a cycle exists because fast gains 1 node per iteration on slow.\n\n2. Finding Entrance: Once slow and fast meet, leave one pointer at the meeting point and reset the other pointer back to the head of the list. Move both pointers at equal speed (1 step at a time). The node where they meet is the exact start of the cycle.\n\nMathematical rationale: If distance to cycle entrance is L, cycle length is C, and meeting point is at distance k from entrance: 2*(L + k) = L + k + n*C => L = n*C - k.",
                "keyBulletPoints": [
                    "Slow pointer moves 1 step; fast pointer moves 2 steps.",
                    "Time Complexity: O(N); Space Complexity: O(1).",
                    "Reset one pointer to head, move both by 1 step to find cycle start."
                ],
                "commonPitfalls": [
                    "Using a HashSet for detection which costs O(N) auxiliary space instead of O(1).",
                    "Forgetting to check fast.next != null before advancing fast.next.next."
                ],
                "followUpQuestions": [
                    "How would you remove the cycle once detected?",
                    "What happens if fast pointer moves 3 steps instead of 2?"
                ]
            },
            {
                "id": "tcs-q5",
                "question": "What is the difference between a Process and a Thread? What is Context Switching?",
                "category": "Operating Systems",
                "frequency": "Asked in 75%+ TCS Technical Rounds",
                "difficulty": "Medium",
                "interviewerExpectation": "Memory address space sharing, PCB vs TCB, overhead of context switching, and multi-threading concurrency issues.",
                "modelAnswer": "A Process is an executing instance of a computer program that possesses its own dedicated, isolated memory address space (text, data, heap, and stack) managed by the OS through a Process Control Block (PCB).\n\nA Thread is a lightweight unit of execution within a process. Multiple threads within the same process share the process's code section, data section, heap, and OS resources (open files, sockets), but each thread maintains its own program counter, register set, and stack space via a Thread Control Block (TCB).\n\nContext Switching is the procedure by which the OS kernel saves the current execution state of an active process or thread and restores the saved state of another ready process or thread so execution can resume. Context switching between processes is computationally expensive because it invalidates CPU caches (TLB) and page tables, whereas thread context switching within the same process is significantly faster because virtual address space remains shared.",
                "keyBulletPoints": [
                    "Process: Isolated memory, heavy creation and context switch overhead.",
                    "Thread: Shared heap/data memory within same process, lightweight, shares address space.",
                    "Context switch saves state into PCB/TCB; process switch flushes TLB/caches."
                ],
                "commonPitfalls": [
                    "Saying threads share their stack (each thread has its own private stack!).",
                    "Failing to explain why process switching is slower than thread switching."
                ],
                "followUpQuestions": [
                    "What are Deadlocks and what are the 4 Coffman conditions?",
                    "What is a Race Condition and how does a Mutex prevent it?"
                ]
            }
        ],
        "behavioralAndHR": [
            {
                "question": "Are you comfortable working in night shifts (24/7 rotations) and relocating anywhere in India?",
                "strategy": "TCS services global 24/7 banking and retail clients across multiple delivery centers (Chennai, Pune, Hyderabad, Bangalore, Kolkata). A direct, enthusiastic 'Yes' with sound reasoning is mandatory.",
                "modelAnswer": "Yes, absolutely. As a fresher stepping into the technology sector, my top priority is immersion and continuous learning. Working in rotational shifts will give me firsthand exposure to global client workflows and production support across different time zones. Furthermore, I am completely comfortable relocating anywhere in India, as working in new cities with diverse engineering teams will help me grow both professionally and personally.",
                "starFormat": {
                    "situation": "College projects often required late-night sprints before hackathon deadlines.",
                    "task": "Collaborate with teammates in different locations to complete client deliverable.",
                    "action": "Adapted sleep schedules, maintained strict documentation, and remained punctual.",
                    "result": "Gained confidence in maintaining high cognitive output regardless of timing."
                }
            },
            {
                "question": "What will you do if TCS assigns you to a technology or project that you did not study in college, like mainframe or legacy ERP?",
                "strategy": "TCS tests learning agility and corporate humility. Show eagerness to master any enterprise platform that drives client business.",
                "modelAnswer": "I welcome it wholeheartedly. While my college coursework focused on languages like Python and Java, I understand that in enterprise IT, technology is a tool to solve business problems. Core computer science fundamentals — logic, data flow, debugging, and systems thinking — transfer across every platform. I would leverage TCS learning portals like iEvolve, complete internal certifications, and quickly become a productive contributor to the team.",
                "starFormat": {
                    "situation": "Assigned an unfamiliar framework during my final year capstone project.",
                    "task": "Build an authentication service within 2 weeks in a language I hadn't studied.",
                    "action": "Read official docs, built small proof-of-concept prototypes, and consulted mentors.",
                    "result": "Successfully delivered the project on time and earned an 'A' grade."
                }
            }
        ],
        "cheatCodesAndLastMinute": [
            "⚡ Revise Method Overloading vs Overriding and write it down with code signatures 30 mins before the call.",
            "⚡ Memorize the query: SELECT MAX(salary) FROM Employee WHERE salary < (SELECT MAX(salary) FROM Employee);",
            "⚡ If the interviewer asks 'Which programming language are you most confident in?', name only ONE and know its memory management (Heap vs Stack, Garbage Collection).",
            "⚡ For your resume project, be ready to answer: 'If 100,000 users visit your project tomorrow, what will break first?'",
            "⚡ Red Flag to Avoid: Never say 'I only want to work in AI/ML' or 'I will not work in testing/support'. TCS values versatile engineers."
        ],
        "codingSnippets": [
            {
                "title": "Find 2nd Highest Salary in SQL",
                "language": "sql",
                "explanation": "Standard subquery approach without using MySQL LIMIT or SQL Server TOP.",
                "code": "SELECT MAX(salary) AS SecondHighestSalary\nFROM Employee\nWHERE salary < (\n    SELECT MAX(salary) FROM Employee\n);"
            },
            {
                "title": "Check Palindrome String (Two-Pointer In-Place)",
                "language": "python",
                "explanation": "Optimal O(N) time and O(1) space comparison ignoring case and non-alphanumeric chars.",
                "code": "def is_palindrome(s: str) -> bool:\n    left, right = 0, len(s) - 1\n    while left < right:\n        while left < right and not s[left].isalnum():\n            left += 1\n        while left < right and not s[right].isalnum():\n            right -= 1\n        if s[left].lower() != s[right].lower():\n            return False\n        left += 1\n        right -= 1\n    return True"
            }
        ]
    },

    "Infosys": {
        "company": "Infosys",
        "fullName": "Infosys Limited",
        "tagline": "Global consulting and software leader — SE, DSE & Specialist Programmer (SP)",
        "badge": "Infosys SP / DSE / SE Track",
        "brandColor": "#0284c7",
        "accentGradient": "from-blue-600 to-indigo-800",
        "hiringTracks": [
            {"name": "Systems Engineer (SE)", "package": "3.6 - 4.0 LPA", "focus": "Aptitude, pseudo-code analysis, basic OOP & SQL"},
            {"name": "Digital Specialist Engineer (DSE)", "package": "6.25 - 6.5 LPA", "focus": "Medium DSA, algorithmic problem solving, clean code"},
            {"name": "Specialist Programmer (SP)", "package": "9.5 - 11.0 LPA", "focus": "Advanced competitive programming, Graphs, Dynamic Programming, Segment Trees"}
        ],
        "overview": "Infosys places immense focus on algorithmic logic, pseudo-code dry-runs aloud, collection frameworks (Java Collections / Python dict & list internals), database normalization, and structured SDLC agile workflows.",
        "selectionRounds": [
            {
                "round": "Round 1",
                "title": "Infosys Online Coding Test",
                "duration": "180 mins",
                "format": "HackWithInfy / InfyTQ / Online Assessment",
                "topics": ["Mathematical logic", "Greedy Algorithms", "Dynamic Programming & Trees (SP)", "String manipulation & Arrays (DSE)"],
                "cutoffTip": "For Specialist Programmer, solving 1.5 to 2 questions completely out of 3 secures the interview invite."
            },
            {
                "round": "Round 2",
                "title": "Technical Interview (TR)",
                "duration": "35 - 50 mins",
                "format": "Algorithmic Walkthrough & Deep CS",
                "topics": ["Logic dry run aloud", "Java/Python Collections mechanics", "Database normalization & ACID", "System flow of resume projects"],
                "cutoffTip": "Always state the brute force approach first, compute its Big-O time, then optimize with HashMaps or two-pointers. Explain your thoughts aloud."
            },
            {
                "round": "Round 3",
                "title": "HR & Cultural Alignment",
                "duration": "15 - 25 mins",
                "format": "Behavioral Evaluation",
                "topics": ["Mysore training campus adaptability", "Continuous assessment readiness", "Team collaboration", "Why Infosys?"],
                "cutoffTip": "Demonstrate excitement about the legendary Mysore training curriculum and high academic discipline."
            }
        ],
        "coreTopicsChecklist": [
            {
                "category": "Algorithmic Logic & Dry Runs",
                "items": [
                    "Array rotation and two-sum using HashMaps (O(N) time)",
                    "Subarray with given sum (Sliding window vs Prefix sum)",
                    "String anagram grouping and frequency counting",
                    "Matrix traversal (Spiral order, diagonal sum)"
                ]
            },
            {
                "category": "Core Java / Python Internals",
                "items": [
                    "HashMap internal working (Buckets, Hash function, Collision handling, LinkedList to Red-Black Tree in Java 8)",
                    "String immutability and the String Constant Pool (SCP)",
                    "ArrayList vs LinkedList (Index lookup O(1) vs insertion O(1))",
                    "Comparable vs Comparator interfaces"
                ]
            },
            {
                "category": "Database Engineering",
                "items": [
                    "ACID properties applied to real bank transfers",
                    "Clustered Index vs Non-Clustered Index (B+ Tree structure)",
                    "DELETE vs TRUNCATE vs DROP differences",
                    "Primary Key vs Foreign Key constraints and cascading deletes"
                ]
            }
        ],
        "frequentQuestions": [
            {
                "id": "inf-q1",
                "question": "How does a HashMap work internally in Java? What happens during a hash collision?",
                "category": "Data Structures & Language Internals",
                "frequency": "Asked in 88%+ Infosys Technical Interviews",
                "difficulty": "Hard",
                "interviewerExpectation": "Explain hashing, hashCode(), equals() contract, buckets, linked list collision chaining, and the Java 8 threshold (TREEIFY_THRESHOLD = 8) transition to Red-Black Tree.",
                "modelAnswer": "A HashMap operates on the principle of hashing using an internal array of Node<K,V> buckets (default capacity 16, load factor 0.75).\n\n1. Put Operation: When you call map.put(key, value), it calculates the key's hash via key.hashCode() and passes it through an internal hash spreader. The bucket index is calculated using index = (n - 1) & hash.\n\n2. Hash Collision: If two distinct keys produce the same index, a collision occurs. In Java, this is handled using Separate Chaining. The new entry is appended to a Singly Linked List at that bucket index. If the key already exists (determined by key.equals()), its value is replaced.\n\n3. Java 8 Enhancement: When the number of collided elements in a single bucket exceeds TREEIFY_THRESHOLD (8 items) and the total table capacity is at least 64, the linked list is converted into a balanced Red-Black Tree (TreeNode). This improves lookup time from O(N) worst-case to O(log N).",
                "keyBulletPoints": [
                    "Default initial capacity: 16; Load factor: 0.75.",
                    "Index formula: index = (n - 1) & hash.",
                    "Collision resolution: Separate chaining via linked list.",
                    "Java 8: Bucket converts from linked list to Red-Black Tree when elements > 8."
                ],
                "commonPitfalls": [
                    "Forgetting to mention the hashCode() and equals() contract.",
                    "Not knowing that Java 8 transforms linked lists to Red-Black Trees for O(log N) lookup."
                ],
                "followUpQuestions": [
                    "What happens if two keys have the same hash code but are not equal?",
                    "Why is String considered the most ideal key for a HashMap? (Immutable, hash code is cached)."
                ]
            },
            {
                "id": "inf-q2",
                "question": "Why is String immutable in Java? What is the String Constant Pool?",
                "category": "Core Java / Language Design",
                "frequency": "Asked in 82%+ Infosys Interviews",
                "difficulty": "Medium",
                "interviewerExpectation": "Security, thread safety, memory efficiency via String Constant Pool (SCP), and caching of hash codes.",
                "modelAnswer": "In Java, String objects are immutable, meaning once created in memory, their state cannot be changed. Any modification (like s.concat() or s.replace()) creates a new String object.\n\nReasons for Immutability:\n1. String Constant Pool (SCP): Strings created via string literals (String s = 'hello') reside in a special memory area in the Heap called the String Constant Pool. Multiple references pointing to identical literals share the same physical object, saving massive heap memory.\n2. Security: Strings are ubiquitous in network connections, database URLs, usernames, and file paths. If strings were mutable, a malicious thread could alter a connection string after validation.\n3. Thread Safety: Immutable objects are inherently thread-safe without needing synchronized locks.\n4. Hash Code Caching: The hashCode() of a String is computed once and cached, making Strings ultra-fast lookup keys in HashMaps.",
                "keyBulletPoints": [
                    "Literals are stored in String Constant Pool (Heap memory).",
                    "Enables caching, massive memory savings, and thread safety.",
                    "Guarantees security for DB URLs and network sockets.",
                    "Cached hashCode speeds up collections."
                ],
                "commonPitfalls": [
                    "Confusing String immutability with final reference variables.",
                    "Not knowing the difference between String literal ('abc') and new String('abc')."
                ],
                "followUpQuestions": [
                    "What is the difference between String, StringBuilder, and StringBuffer?",
                    "What does the String.intern() method do?"
                ]
            },
            {
                "id": "inf-q3",
                "question": "What is the difference between DELETE, TRUNCATE, and DROP commands in SQL?",
                "category": "DBMS & SQL",
                "frequency": "Asked in 78%+ Infosys Interviews",
                "difficulty": "Easy",
                "interviewerExpectation": "DML vs DDL classification, logging/rollback capabilities, reset of identity columns, and performance implications.",
                "modelAnswer": "1. DELETE (DML - Data Manipulation Language):\n- Removes specific rows based on an optional WHERE clause.\n- Logs each deleted row individually in the transaction log, meaning it can be rolled back.\n- Does not reset AUTO_INCREMENT / IDENTITY counter.\n- Slower for large datasets because of per-row logging and trigger firings.\n\n2. TRUNCATE (DDL - Data Definition Language):\n- Removes ALL rows from a table without filtering.\n- Deallocates entire data pages rather than logging row by row; runs much faster.\n- Resets table IDENTITY / AUTO_INCREMENT counter back to seed value.\n- Cannot be rolled back in some legacy databases (though in modern engines like PostgreSQL/SQL Server within explicit transactions it can be).\n\n3. DROP (DDL - Data Definition Language):\n- Deletes the entire table structure along with its data, indexes, constraints, and triggers.\n- The table ceases to exist in the database catalog.",
                "keyBulletPoints": [
                    "DELETE: DML, row-by-row logging, supports WHERE, can rollback, does not reset identity.",
                    "TRUNCATE: DDL, deallocates pages, no WHERE, resets identity, faster.",
                    "DROP: DDL, deletes complete schema and table from existence."
                ],
                "commonPitfalls": [
                    "Saying TRUNCATE cannot be rolled back under any circumstances (in SQL Server and PostgreSQL, TRUNCATE inside a BEGIN TRANSACTION can be rolled back).",
                    "Forgetting that TRUNCATE resets the AUTO_INCREMENT counter while DELETE does not."
                ],
                "followUpQuestions": [
                    "Can you use TRUNCATE if a foreign key references the table? (No, foreign key constraint prevents it)."
                ]
            }
        ],
        "behavioralAndHR": [
            {
                "question": "Are you ready to undergo the rigorous training curriculum at the Infosys Mysore campus?",
                "strategy": "Infosys takes immense pride in its Mysore Global Education Center. Show reverence for the campus and high confidence in clearing the continuous assessments.",
                "modelAnswer": "Yes, I am genuinely excited about the Mysore training program. Infosys Mysore is globally recognized as one of the finest corporate tech universities in the world. I understand that the curriculum involves intensive hands-on lab sessions and rigorous continuous evaluations. Throughout my college engineering degree, I maintained disciplined study habits, and I look forward to immersing myself in modern enterprise architectures and software engineering best practices there.",
                "starFormat": {
                    "situation": "Faced 6 continuous lab exams in final semester alongside capstone project.",
                    "task": "Maintain a GPA above 8.5 while finishing project deliverables.",
                    "action": "Created daily structured study blocks and peer-reviewed code assignments.",
                    "result": "Cleared all subjects with distinction and strengthened learning stamina."
                }
            }
        ],
        "cheatCodesAndLastMinute": [
            "⚡ Dry-run all coding questions ALOUD. Infosys interviewers mark candidates down if they sit in silence.",
            "⚡ Write out the difference between ArrayList vs LinkedList and String vs StringBuilder on your revision sheet.",
            "⚡ Be ready to explain the 4 ACID properties using an ATM withdrawal or money transfer example.",
            "⚡ Red flag: Guessing an answer incorrectly instead of saying 'I haven't worked with that specific feature, but based on my CS fundamentals, here is how I think it operates.'"
        ],
        "codingSnippets": [
            {
                "title": "Two Sum (O(N) Time using HashMap)",
                "language": "python",
                "explanation": "Find indices of two numbers that add up to target in single pass.",
                "code": "def two_sum(nums: list[int], target: int) -> list[int]:\n    seen = {}\n    for i, num in enumerate(nums):\n        complement = target - num\n        if complement in seen:\n            return [seen[complement], i]\n        seen[num] = i\n    return []"
            }
        ]
    },

    "Amazon": {
        "company": "Amazon",
        "fullName": "Amazon",
        "tagline": "The Bar-Raiser Standard — SDE-1, Intern & Distributed Systems",
        "badge": "Amazon SDE-1 / Bar Raiser Track",
        "brandColor": "#f59e0b",
        "accentGradient": "from-amber-500 via-orange-600 to-amber-700",
        "hiringTracks": [
            {"name": "SDE Intern", "package": "₹80,000 - ₹1,10,000 / month stipend", "focus": "Medium DSA, Clean Object-Oriented Design, STAR Principles"},
            {"name": "SDE-1 (Full-Time)", "package": "28 - 45 LPA (Base + Stocks + Sign-on)", "focus": "Medium/Hard DSA, Trees/Graphs/DP, Low-Level Design (LLD), 16 Leadership Principles"}
        ],
        "overview": "Amazon places non-negotiable emphasis on strict DSA optimality (Big-O time and space bounds), low-level object-oriented design, edge case rigor, and deep alignment with Amazon's 16 Leadership Principles evaluated via structured STAR behavioral answers.",
        "selectionRounds": [
            {
                "round": "Round 1",
                "title": "Online Assessment (OA)",
                "duration": "90 mins",
                "format": "HackerRank OA2 / OA3",
                "topics": ["2 Medium/Hard DSA Coding Questions", "Amazon Work Style Assessment (LP scenarios)"],
                "cutoffTip": "All public and hidden test cases must pass on both questions. Work style assessment must strictly reflect Customer Obsession, Ownership, and Bias for Action."
            },
            {
                "round": "Round 2",
                "title": "Technical Round 1 (DSA & Problem Solving)",
                "duration": "60 mins",
                "format": "Live 1-on-1 Coding on Amazon Chime",
                "topics": ["Trees, Binary Search, Graphs (BFS/DFS), Dynamic Programming", "15 mins of STAR Leadership Principle behavioral questions"],
                "cutoffTip": "Ask clarifying questions before touching code. Validate inputs (null, empty, negative, duplicates) before writing algorithms."
            },
            {
                "round": "Round 3",
                "title": "Technical Round 2 (LLD & Data Structures)",
                "duration": "60 mins",
                "format": "Low-Level Design / Clean Architecture",
                "topics": ["Design Parking Lot / LRU Cache / File System / Elevator", "SOLID design principles & design patterns", "STAR Leadership behavioral story"],
                "cutoffTip": "Focus on extensibility, encapsulation, and interface segregation. Do not jump to coding before clarifying requirements."
            },
            {
                "round": "Round 4",
                "title": "Bar Raiser Round",
                "duration": "60 mins",
                "format": "Conducted by a certified Amazon Bar-Raiser outside the hiring team",
                "topics": ["Deep STAR behavioral interrogation on past failures and disagreements", "Challenging algorithmic problem under ambiguity"],
                "cutoffTip": "The Bar Raiser ensures every new hire raises the collective median talent bar. Be honest, self-critical, and quantify all project results."
            }
        ],
        "coreTopicsChecklist": [
            {
                "category": "High-Frequency DSA Patterns",
                "items": [
                    "Topological Sort (Course Schedule, Task dependency resolution)",
                    "Binary Tree Lowest Common Ancestor & Diameter",
                    "LRU Cache implementation (HashMap + Doubly Linked List)",
                    "Two Pointers & Sliding Window (Longest substring without repeating characters)",
                    "Monotonic Stack (Next greater element, Daily temperatures)",
                    "Dijkstra's & BFS shortest path in unweighted vs weighted graphs"
                ]
            },
            {
                "category": "Low-Level System Design (LLD)",
                "items": [
                    "SOLID Principles: Single Responsibility, Open/Closed, Liskov, Interface Segregation, Dependency Inversion",
                    "Factory Pattern, Singleton (Thread-safe double-checked locking), Strategy Pattern, Observer Pattern",
                    "Concurrency: Mutex vs Semaphore, thread deadlocks, synchronized blocks"
                ]
            },
            {
                "category": "Amazon 16 Leadership Principles (LP)",
                "items": [
                    "1. Customer Obsession (Work backwards from customer pain points)",
                    "2. Ownership (Think long term; never say 'that's not my job')",
                    "3. Bias for Action (Speed matters; calculated risk taking)",
                    "4. Deep Dive (Stay connected to details; metrics-driven)",
                    "5. Have Backbone; Disagree and Commit (Challenge decisions with data, then execute 100%)",
                    "6. Deliver Results (Focus on key inputs and deliver despite setbacks)"
                ]
            }
        ],
        "frequentQuestions": [
            {
                "id": "amz-q1",
                "question": "Implement an LRU (Least Recently Used) Cache with O(1) get() and O(1) put() operations.",
                "category": "Data Structures & System Design",
                "frequency": "One of the most frequently asked Amazon questions of all time",
                "difficulty": "Hard",
                "interviewerExpectation": "Recognize that a HashMap provides O(1) lookup but cannot order by recency, whereas a Doubly Linked List provides O(1) node deletion and insertion at head/tail. Combine both data structures.",
                "modelAnswer": "An LRU Cache requires two data structures combined:\n1. A Hash Map (dictionary) mapping keys to Doubly Linked List Node pointers, enabling O(1) key lookups.\n2. A Doubly Linked List maintaining the chronological order of usage with pseudo head and tail sentinel nodes.\n\nMechanism:\n- get(key): If key exists in hash map, get the node pointer, move the node to the front (head) of the doubly linked list, and return value. Time: O(1).\n- put(key, value): If key already exists, update value and move node to head. If key is new: create new node, insert at head, and add to map. If total items exceed capacity, remove the least recently used node from tail of the doubly linked list and delete its key from the hash map. Time: O(1).",
                "keyBulletPoints": [
                    "HashMap provides O(1) lookup.",
                    "Doubly Linked List provides O(1) removal and insertion at head.",
                    "Pseudo head and tail dummy nodes eliminate edge case null-checks."
                ],
                "commonPitfalls": [
                    "Using Singly Linked List (cannot delete a node in O(1) because you need the previous node pointer!).",
                    "Forgetting to evict from both the Linked List AND the HashMap."
                ],
                "followUpQuestions": [
                    "How would you make this LRU Cache thread-safe for high concurrency? (ReadWriteLock or ConcurrentHashMap with segmented locking).",
                    "What is LFU (Least Frequently Used) cache and how does it differ?"
                ]
            },
            {
                "id": "amz-q2",
                "question": "Tell me about a time you made a critical decision without having all the information or data you needed. (Bias for Action)",
                "category": "Amazon Leadership Principles (LP)",
                "frequency": "Asked in 85%+ Amazon Behavioral Interviews",
                "difficulty": "Medium",
                "interviewerExpectation": "Demonstrate the 'Bias for Action' and 'Ownership' LPs. Amazon values calculated risk-taking when speed matters, two-way door decisions, and learning from outcomes.",
                "modelAnswer": "Situation: During our college team's final hackathon project, our third-party weather forecast API abruptly instituted strict rate limits 6 hours before project submission, causing client dashboard timeouts.\n\nTask: We had incomplete documentation on alternative commercial APIs and no budget to purchase enterprise tier access. I needed to restore dashboard availability without stalling frontend progress.\n\nAction: I evaluated the decision as a 'two-way door' (reversible). Instead of waiting for team consensus or spending hours searching for obscure APIs, I made the call to implement an in-memory Redis caching layer with a fallback mock service providing interpolated historical data for identical coordinates. I communicated this decision transparently to our judges as an intentional resilience strategy.\n\nResult: Our dashboard responded in sub-20ms with 100% uptime during live judge evaluations. When the API rate limit reset, our cache automatically warmed up without code rewrites, and we placed 2nd out of 45 teams.",
                "keyBulletPoints": [
                    "Clear STAR structure with Situation, Task, Action, and quantifiable Result.",
                    "Understood distinction between one-way vs two-way door decisions.",
                    "Showed personal initiative and ownership without waiting to be told."
                ],
                "commonPitfalls": [
                    "Using 'We' instead of 'I' (Amazon interviewers want to know YOUR individual contribution).",
                    "Telling a story where you waited for instructions instead of taking calculated action."
                ],
                "followUpQuestions": [
                    "What would you have done if your decision turned out to be wrong?",
                    "How do you distinguish between a reversible and irreversible decision?"
                ]
            }
        ],
        "behavioralAndHR": [
            {
                "question": "Tell me about a time you disagreed with a teammate or senior. How did you handle it? (Have Backbone; Disagree and Commit)",
                "strategy": "Never say 'I have never had a disagreement'. Show professional data-driven debate, mutual respect, and 100% full commitment once the final decision was made.",
                "modelAnswer": "Situation: While building a fullstack inventory dashboard for a local retailer, our lead developer wanted to store all user transaction logs as unindexed JSON documents in MongoDB to maximize write throughput.\n\nTask: I believed this approach would cause serious read latency degradation and lack transactional ACID safety during simultaneous checkout spikes.\n\nAction: Instead of emotional confrontation, I ran benchmark load tests simulating 500 concurrent orders and charted query response times. The unindexed JSON approach degraded to 3.8s response times, whereas a normalized PostgreSQL schema with composite indexing executed in 110ms. I presented the metrics objectively to the team.\n\nResult: The lead developer agreed with the data and we adopted PostgreSQL. Most importantly, I committed 100% to optimizing the migration scripts and we launched 3 days ahead of schedule.",
                "starFormat": {
                    "situation": "Disagreement on MongoDB vs PostgreSQL for financial checkout logs.",
                    "task": "Advocate for system reliability without causing team friction.",
                    "action": "Generated objective benchmark data showing 3.8s vs 110ms latency.",
                    "result": "Team aligned on metrics; successfully launched 3 days ahead of schedule."
                }
            }
        ],
        "cheatCodesAndLastMinute": [
            "⚡ Structure EVERY behavioral answer with strict STAR: Situation (20s) -> Task (20s) -> Action (90s) -> Result (30s with metrics).",
            "⚡ Always say 'I' instead of 'We'. Amazon bar-raisers will interrupt you if you say 'We did this'.",
            "⚡ Before writing code, state: 'Here are the edge cases I am considering: empty input, null input, negative numbers, single element array, and integer overflow.'",
            "⚡ State time and space complexity explicitly for both optimal and naive approaches before writing a single line of code."
        ],
        "codingSnippets": [
            {
                "title": "LRU Cache Skeleton (Python Doubly Linked List + Dict)",
                "language": "python",
                "explanation": "Core skeleton showing pseudo-head and tail sentinels for O(1) operations.",
                "code": "class Node:\n    def __init__(self, key=0, val=0):\n        self.key, self.val = key, val\n        self.prev = self.next = None\n\nclass LRUCache:\n    def __init__(self, capacity: int):\n        self.cap = capacity\n        self.cache = {} # key -> node\n        self.head, self.tail = Node(), Node()\n        self.head.next = self.tail\n        self.tail.prev = self.head\n\n    def _remove(self, node):\n        node.prev.next = node.next\n        node.next.prev = node.prev\n\n    def _add_to_front(self, node):\n        node.next = self.head.next\n        node.prev = self.head\n        self.head.next.prev = node\n        self.head.next = node\n\n    def get(self, key: int) -> int:\n        if key in self.cache:\n            node = self.cache[key]\n            self._remove(node)\n            self._add_to_front(node)\n            return node.val\n        return -1"
            }
        ]
    },

    "Wipro": {
        "company": "Wipro",
        "fullName": "Wipro Limited",
        "tagline": "Elite National Talent Hunt (NTH) & Turbo Placement Track",
        "badge": "Wipro Elite NTH / Turbo Track",
        "brandColor": "#7c3aed",
        "accentGradient": "from-purple-600 via-violet-700 to-indigo-900",
        "hiringTracks": [
            {"name": "Elite NTH", "package": "3.5 - 3.8 LPA", "focus": "Core programming, foundational DSA, clear English communication"},
            {"name": "Turbo", "package": "6.5 - 7.0 LPA", "focus": "Advanced algorithms, software engineering principles, fullstack architecture"}
        ],
        "overview": "Wipro interviews test clean fundamental programming logic (loops, arrays, string manipulations), memory allocation differences, database constraints, SDLC Agile ceremonies, and polite, structured client-facing communication in English.",
        "selectionRounds": [
            {
                "round": "Round 1",
                "title": "Wipro Elite NTH Assessment",
                "duration": "128 mins",
                "format": "Aptitude + Written Communication + 2 Coding Questions",
                "topics": ["Quantitative & Analytical Reasoning", "Essay / English comprehension", "2 Coding Questions (Easy & Medium)"],
                "cutoffTip": "Written communication is graded automatically for grammar and spelling. Keep sentences crisp without typos."
            },
            {
                "round": "Round 2",
                "title": "Technical Interview (TR)",
                "duration": "30 - 40 mins",
                "format": "1-on-1 Interview",
                "topics": ["Pointers or Garbage Collection", "Data Structures (Stack, Queue, Tree)", "SQL queries and joins", "Resume project implementation"],
                "cutoffTip": "Always articulate code step-by-step. If asked to reverse an array or string, explain both iterative and recursive approaches."
            },
            {
                "round": "Round 3",
                "title": "HR & Business Readiness",
                "duration": "15 - 20 mins",
                "format": "HR Interview",
                "topics": ["Relocation flexibility across India", "Wipro core values (Spirit of Wipro)", "Client interaction readiness"],
                "cutoffTip": "Express genuine enthusiasm for long-term career growth at Wipro and high ethical standards."
            }
        ],
        "coreTopicsChecklist": [
            {
                "category": "Programming & Memory Management",
                "items": [
                    "Stack vs Heap memory allocation differences",
                    "Pass by value vs Pass by reference in Java/C++/Python",
                    "Recursion: Base case identification and StackOverflow prevention",
                    "Static vs Dynamic memory allocation (malloc/free vs new/delete)"
                ]
            },
            {
                "category": "Software Engineering & SDLC",
                "items": [
                    "Waterfall vs Agile methodology (Sprints, Daily standups, Retrospectives)",
                    "Software Testing: Unit testing vs Integration testing vs System testing",
                    "Git basics: Git pull vs Git fetch, resolving merge conflicts"
                ]
            }
        ],
        "frequentQuestions": [
            {
                "id": "wip-q1",
                "question": "What is the difference between Stack Memory and Heap Memory? How does Garbage Collection work?",
                "category": "Language Internals & Memory",
                "frequency": "Asked in 85%+ Wipro Technical Interviews",
                "difficulty": "Medium",
                "interviewerExpectation": "Explain allocation lifecycle, speed of execution, scope of variables, and automated memory reclamation.",
                "modelAnswer": "Stack Memory is used for static memory allocation and the execution of threads. It stores primitive values and references to objects created in the heap. Allocation and deallocation happen in LIFO (Last-In-First-Out) order automatically as functions are called and return. It is very fast and thread-safe because each thread has its own private stack. If stack space runs out (e.g. infinite recursion), a StackOverflowError occurs.\n\nHeap Memory is used for dynamic memory allocation where objects and JRE classes are stored at runtime. Memory here is shared globally across all threads. Access to heap memory is slower than stack. When heap memory is full, an OutOfMemoryError occurs.\n\nGarbage Collection (GC) is the automated background process in environments like the JVM or Python runtime that identifies and reclaims heap memory occupied by objects that are no longer reachable from any live reference (root pointers).",
                "keyBulletPoints": [
                    "Stack: LIFO, fast, thread-private, stores method frames and local primitive variables.",
                    "Heap: Global, dynamic objects, slower, managed by Garbage Collector.",
                    "StackOverflowError vs OutOfMemoryError."
                ],
                "commonPitfalls": [
                    "Thinking objects are stored in the stack (only the reference pointer lives in the stack; the actual object instance lives in the heap).",
                    "Claiming developers can force garbage collection (System.gc() is merely a suggestion to the JVM)."
                ],
                "followUpQuestions": [
                    "Can you force the JVM to run Garbage Collection? (No, System.gc() only requests it).",
                    "What are memory leaks and how can they happen in Java despite Garbage Collection?"
                ]
            }
        ],
        "behavioralAndHR": [
            {
                "question": "What would you do if a client escalates that your delivered code has a critical bug right before a major release?",
                "strategy": "Demonstrate calm ownership, triage communication, root cause analysis, and preventive retrospective.",
                "modelAnswer": "First, I would remain calm and acknowledge the client's concern immediately so they know it is treated with top priority. I would replicate the bug in a staging environment to determine severity and impact. If a hotfix is straightforward, I would implement and peer-review the patch, verify with unit tests, and deploy safely. If the root cause is complex, I would communicate a clear workaround to keep client operations running while working relentlessly on the permanent fix.",
                "starFormat": {
                    "situation": "Bug reported in college registration portal 2 hours before enrollments opened.",
                    "task": "Resolve database lock contention causing registration timeouts.",
                    "action": "Indexed the student ID column and optimized concurrent connection pool.",
                    "result": "Restored portal responsiveness to 80ms and completed registrations without errors."
                }
            }
        ],
        "cheatCodesAndLastMinute": [
            "⚡ Speak in complete English sentences without trailing off or using fillers like 'you know' or 'basically'.",
            "⚡ Practice writing basic array reversal and Fibonacci code on a plain piece of paper.",
            "⚡ Know the 4 core values of Wipro: Be passionate about clients' success, Treat each person with respect, Be global and responsible, Unyielding integrity."
        ],
        "codingSnippets": [
            {
                "title": "Reverse Array In-Place",
                "language": "python",
                "explanation": "Two-pointer swap without creating extra array.",
                "code": "def reverse_array(arr: list) -> list:\n    left, right = 0, len(arr) - 1\n    while left < right:\n        arr[left], arr[right] = arr[right], arr[left]\n        left += 1\n        right -= 1\n    return arr"
            }
        ]
    },

    "Accenture": {
        "company": "Accenture",
        "fullName": "Accenture",
        "tagline": "Global Professional Services Leader — ASE & Advanced ASE (AASE)",
        "badge": "Accenture ASE / AASE Track",
        "brandColor": "#06b6d4",
        "accentGradient": "from-cyan-600 via-teal-700 to-slate-900",
        "hiringTracks": [
            {"name": "Associate Software Engineer (ASE)", "package": "4.5 LPA", "focus": "Cognitive ability, technical assessment, cloud basics, and communication"},
            {"name": "Advanced ASE (AASE)", "package": "6.5 LPA", "focus": "Coding, fullstack API integration, Cloud concepts, Agile workflows"}
        ],
        "overview": "Accenture looks for cloud awareness (IaaS/PaaS/SaaS, AWS/Azure basics), modern REST API architectures, version control (Git), and strong collaborative client skills.",
        "selectionRounds": [
            {
                "round": "Round 1",
                "title": "Cognitive & Technical Assessment",
                "duration": "90 mins",
                "format": "Online MCQ (Elimination Round)",
                "topics": ["English Ability & Critical Reasoning", "Pseudo-code evaluation", "Cloud Computing & MS Office basics", "Networking & Security"],
                "cutoffTip": "Must clear sectional cutoffs in both Cognitive and Technical sections to qualify for Coding."
            },
            {
                "round": "Round 2",
                "title": "Coding Assessment",
                "duration": "45 mins",
                "format": "2 Coding Questions",
                "topics": ["Array transformations", "String manipulation & parsing", "Basic math and matrices"],
                "cutoffTip": "Clearing both coding questions opens eligibility for the higher 6.5 LPA Advanced ASE package."
            },
            {
                "round": "Round 3",
                "title": "Communication Assessment",
                "duration": "20 mins",
                "format": "Automated Voice Bot Assessment",
                "topics": ["Reading aloud", "Repeat sentences", "Fluency & pronunciation", "Story retelling"],
                "cutoffTip": "Speak clearly and steadily into your microphone without artificial accents."
            },
            {
                "round": "Round 4",
                "title": "Technical & HR Interview",
                "duration": "25 - 35 mins",
                "format": "Combined Panel Interview",
                "topics": ["Resume projects & tech stack rationale", "Cloud fundamentals", "Handling ambiguity and client deadlines"],
                "cutoffTip": "Connect your technical project choices to business outcomes (e.g. how your API reduced user wait time)."
            }
        ],
        "coreTopicsChecklist": [
            {
                "category": "Cloud & Modern Architecture",
                "items": [
                    "Cloud service models: IaaS vs PaaS vs SaaS with concrete examples",
                    "Public vs Private vs Hybrid cloud deployments",
                    "RESTful API design: HTTP methods (GET, POST, PUT, PATCH, DELETE) and status codes (200, 201, 400, 401, 403, 404, 500)",
                    "Microservices vs Monolithic architecture trade-offs"
                ]
            },
            {
                "category": "Agile & DevOps Basics",
                "items": [
                    "Git commands: git commit, git push, git pull, git branch, git merge vs rebase",
                    "CI/CD Pipeline concepts (Automated build, test, and deploy)",
                    "Agile Ceremonies: Sprint Planning, Daily Scrum, Sprint Review, Retrospective"
                ]
            }
        ],
        "frequentQuestions": [
            {
                "id": "acc-q1",
                "question": "Explain the differences between IaaS, PaaS, and SaaS with real-world examples.",
                "category": "Cloud Computing",
                "frequency": "Asked in 85%+ Accenture Technical Interviews",
                "difficulty": "Easy",
                "interviewerExpectation": "Define what the cloud provider manages vs what the customer manages in each layer.",
                "modelAnswer": "Cloud computing services are categorized into three primary service tiers based on the level of management shared between the cloud provider and the consumer:\n\n1. IaaS (Infrastructure as a Service):\n- Provider delivers fundamental compute, networking, and storage hardware.\n- Consumer manages OS, runtime, middleware, data, and applications.\n- Examples: AWS EC2, Google Compute Engine, Microsoft Azure Virtual Machines.\n\n2. PaaS (Platform as a Service):\n- Provider manages hardware, operating systems, and runtime environments.\n- Consumer only develops, deploys, and manages their application code and data.\n- Examples: AWS Elastic Beanstalk, Google App Engine, Heroku.\n\n3. SaaS (Software as a Service):\n- Provider hosts and manages the entire software application end-to-end.\n- Consumer accesses the software directly via web browser or mobile client.\n- Examples: Google Workspace (Gmail/Docs), Microsoft 365, Salesforce, Dropbox.",
                "keyBulletPoints": [
                    "IaaS: Rent raw virtual hardware (EC2, Azure VM); you manage OS and apps.",
                    "PaaS: Rent development platform (Beanstalk, Heroku); you manage only code.",
                    "SaaS: Complete ready-to-use software accessed over the web (Gmail, Office 365)."
                ],
                "commonPitfalls": [
                    "Confusing PaaS with SaaS (e.g., calling Heroku a SaaS).",
                    "Failing to mention the shared responsibility security model."
                ],
                "followUpQuestions": [
                    "What is Serverless computing (AWS Lambda)? Where does it fit?",
                    "What are the benefits of deploying applications in multi-cloud environments?"
                ]
            }
        ],
        "behavioralAndHR": [
            {
                "question": "Tell me about a time you worked in a team where a member was not contributing. How did you handle it?",
                "strategy": "Show empathy, private dialogue, understanding roadblocks, and professional outcome without passive aggressiveness.",
                "modelAnswer": "Situation: During our final semester web application project, one of our 4 teammates missed consecutive standup meetings and stopped submitting their assigned database schema tasks.\n\nTask: Ensure the project remained on track without alienating our teammate or creating animosity.\n\nAction: Instead of complaining to our professor, I reached out to him privately over a call. I discovered he was struggling with complex SQL join queries and felt overwhelmed. I spent an afternoon pair-programming with him on the initial tables, broke his remaining tasks into bite-sized modules, and set up daily 10-minute check-ins.\n\nResult: He gained confidence, completed all remaining database migrations on time, and our team scored the highest grade in the department.",
                "starFormat": {
                    "situation": "Teammate disengaged due to technical struggles with SQL.",
                    "task": "Re-engage teammate and keep project deliverable on schedule.",
                    "action": "Conducted 1-on-1 pair programming and modularized his tasks.",
                    "result": "Successfully delivered project on time with full team participation."
                }
            }
        ],
        "cheatCodesAndLastMinute": [
            "⚡ Know HTTP status codes: 200 OK, 201 Created, 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 500 Internal Server Error.",
            "⚡ Be prepared to explain Git branch workflows and how you resolve merge conflicts.",
            "⚡ Highlight how your technical decisions solve end-user and client business problems."
        ],
        "codingSnippets": [
            {
                "title": "REST API Endpoint with Express/Node or Flask",
                "language": "python",
                "explanation": "Clean RESTful pattern returning JSON and appropriate status codes.",
                "code": "from flask import Flask, jsonify, request\n\napp = Flask(__name__)\nitems = {}\n\n@app.route('/api/items/<item_id>', methods=['GET'])\ndef get_item(item_id):\n    item = items.get(item_id)\n    if not item:\n        return jsonify({'error': 'Item not found'}), 404\n    return jsonify(item), 200"
            }
        ]
    },

    "Google": {
        "company": "Google",
        "fullName": "Google",
        "tagline": "Engineering Excellence — SWE (Software Engineer L3/L4)",
        "badge": "Google SWE Track",
        "brandColor": "#ea4335",
        "accentGradient": "from-red-500 via-amber-500 to-blue-600",
        "hiringTracks": [
            {"name": "Software Engineer (L3)", "package": "32 - 55 LPA (Base + GSU Stocks + Bonus)", "focus": "Rigorous Algorithmic Optimization, Graphs, DP, Scalable Clean Code, Googleyness"}
        ],
        "overview": "Google values algorithmic elegance, deep mathematical curiosity, optimal Big-O bounds, clean modular code without global side-effects, and 'Googleyness' (intellectual humility, collaboration, and ethical clarity).",
        "selectionRounds": [
            {
                "round": "Round 1",
                "title": "Technical Phone Screen",
                "duration": "45 mins",
                "format": "Google Docs / Shared Coding Editor",
                "topics": ["1-2 Challenging Algorithmic Problems", "Data structures & complexity analysis"],
                "cutoffTip": "Write clean, readable, production-grade code. Avoid cryptic variable names; write modular helper functions."
            },
            {
                "round": "Round 2",
                "title": "Onsite Coding Rounds (3-4 Rounds)",
                "duration": "45 mins each",
                "format": "Deep Problem Solving",
                "topics": ["Graph algorithms (Dijkstra, Topological Sort)", "Binary Search on Answer Space", "Dynamic Programming & Trees"],
                "cutoffTip": "Always verify edge cases (empty inputs, integer overflow) before stating that your code is complete."
            },
            {
                "round": "Round 3",
                "title": "Googleyness & Leadership",
                "duration": "45 mins",
                "format": "Behavioral Evaluation",
                "topics": ["Intellectual humility", "Handling ambiguity", "Doing the right thing for users", "Thriving in ambiguity"],
                "cutoffTip": "Demonstrate curiosity and admit when you do not know something rather than pretending."
            }
        ],
        "coreTopicsChecklist": [
            {
                "category": "Advanced Algorithmic Patterns",
                "items": [
                    "Binary Search on Continuous and Discrete Answer Spaces",
                    "Graph Traversal: BFS, DFS, Strongly Connected Components (Tarjan/Kosaraju)",
                    "Trie data structure for prefix matching and autocomplete",
                    "Disjoint Set Union (Union-Find) with path compression and rank"
                ]
            }
        ],
        "frequentQuestions": [
            {
                "id": "goog-q1",
                "question": "Given a large dictionary of words and a search string, how would you find all words matching a given prefix in real-time?",
                "category": "Data Structures",
                "frequency": "Standard Google Interview Theme",
                "difficulty": "Hard",
                "interviewerExpectation": "Identify the Trie (Prefix Tree) as the optimal structure over HashMaps or brute-force scanning. Discuss memory optimization and top-K search with Heaps.",
                "modelAnswer": "A Trie (Prefix Tree) is the optimal data structure. Each node in a Trie represents a character and contains an array or hash map of child pointers corresponding to subsequent characters, along with a boolean flag indicating if the node marks the termination of a valid word.\n\n1. Search for Prefix: Traverse down the Trie character by character. If any character is missing, return empty. This takes O(L) time where L is the length of the prefix.\n2. Collect Matching Words: Once the prefix node is reached, perform a DFS traversal starting from that node to collect all reachable complete words.\n3. Optimization for Top-K: In high-scale production systems (like Google Search autocomplete), storing a Min-Heap of the top-K highest-frequency words directly at each Trie node allows instant O(1) retrieval of recommendations without needing full subtree DFS traversals.",
                "keyBulletPoints": [
                    "Trie lookup takes O(L) where L is prefix length.",
                    "Pre-computing top-K recommendations at each node enables sub-millisecond autocomplete.",
                    "Radix Tree / Patricia Trie optimizes memory by compressing single-child chains."
                ],
                "commonPitfalls": [
                    "Using a simple List of strings requiring O(N * L) linear scan on every keystroke.",
                    "Forgetting to discuss memory overhead of sparse child pointer arrays."
                ],
                "followUpQuestions": [
                    "How would you distribute a massive Trie across multiple machines if it exceeds memory?"
                ]
            }
        ],
        "behavioralAndHR": [
            {
                "question": "Tell me about a time you realized you were wrong midway through an engineering project. How did you handle it?",
                "strategy": "Googleyness values intellectual humility. Show fast pivoting based on new evidence.",
                "modelAnswer": "During our campus hackathon, I initially advocated for building custom web-socket infrastructure from scratch for live notifications. Midway through implementation, I realized connection drops were causing unhandled memory leaks. Instead of stubbornly persisting to defend my idea, I openly acknowledged the flaw to my team, swapped in Firebase Realtime Database within 2 hours, and stabilized our application before demonstrations.",
                "starFormat": {
                    "situation": "Custom websocket architecture encountered unhandled memory leaks.",
                    "task": "Acknowledge miscalculation and stabilize application before demo.",
                    "action": "Transparently communicated to team and migrated to managed Firebase in 2 hours.",
                    "result": "Achieved zero dropped connections during final live demonstration."
                }
            }
        ],
        "cheatCodesAndLastMinute": [
            "⚡ Communicate continuously. Silence for more than 45 seconds is considered a red flag by Google interviewers.",
            "⚡ Name variables descriptively (e.g., `prefix_node` instead of `p`).",
            "⚡ Test your code by dry-running with a concrete sample input, tracing variable states step-by-step."
        ],
        "codingSnippets": [
            {
                "title": "Trie (Prefix Tree) Implementation",
                "language": "python",
                "explanation": "Clean TrieNode class supporting insert and startsWith prefix lookup.",
                "code": "class TrieNode:\n    def __init__(self):\n        self.children = {}\n        self.is_word = False\n\nclass Trie:\n    def __init__(self):\n        self.root = TrieNode()\n\n    def insert(self, word: str) -> None:\n        curr = self.root\n        for char in word:\n            if char not in curr.children:\n                curr.children[char] = TrieNode()\n            curr = curr.children[char]\n        curr.is_word = True\n\n    def starts_with(self, prefix: str) -> bool:\n        curr = self.root\n        for char in prefix:\n            if char not in curr.children:\n                return False\n            curr = curr.children[char]\n        return True"
            }
        ]
    },

    "Startup": {
        "company": "Startup",
        "fullName": "High-Growth Tech Startups",
        "tagline": "High Agency & Fast Execution — Product Engineers & Fullstack SDEs",
        "badge": "High-Growth Startup Track",
        "brandColor": "#10b981",
        "accentGradient": "from-emerald-500 via-teal-600 to-slate-950",
        "hiringTracks": [
            {"name": "Fullstack SDE / Product Engineer", "package": "12 - 30 LPA + ESOPs", "focus": "Fast execution, shipping production code, practical debugging, high ownership"}
        ],
        "overview": "Startups care deeply about whether you can take an ambiguous requirement, build a working production prototype end-to-end, debug live outages under pressure, and think like a product owner rather than waiting for rigid specs.",
        "selectionRounds": [
            {
                "round": "Round 1",
                "title": "Machine Coding / Take-Home Challenge",
                "duration": "2 - 4 hours",
                "format": "Real-world App / Microservice",
                "topics": ["Build a rate-limited REST API or responsive frontend dashboard", "Clean folder structure & Git history"],
                "cutoffTip": "Treat take-home tasks like real production pull requests: include unit tests, a detailed README, and environment configs."
            },
            {
                "round": "Round 2",
                "title": "Live Architecture & Debugging",
                "duration": "60 mins",
                "format": "Pair Programming with Senior Engineers",
                "topics": ["Triage a live broken API", "Database indexing & connection pooling", "State management & caching"],
                "cutoffTip": "Think aloud. Startups love developers who use browser dev tools, print statements, or debuggers pragmatically."
            },
            {
                "round": "Round 3",
                "title": "Founder / Culture Fit",
                "duration": "30 - 45 mins",
                "format": "Direct Discussion with Founders or CTO",
                "topics": ["High agency & hustle", "Why early-stage startups over large MNCs?", "Product intuition"],
                "cutoffTip": "Showcase projects you built because of curiosity or user pain points, not just mandatory college coursework."
            }
        ],
        "coreTopicsChecklist": [
            {
                "category": "Fullstack Practical Architecture",
                "items": [
                    "Authentication: JWT vs Session cookies (CSRF, XSS, HttpOnly, SameSite)",
                    "Database Indexing: B-Tree vs Hash index, Composite index column order",
                    "Asynchronous background workers: Redis Queues, Celery, BullMQ",
                    "API Rate Limiting: Token Bucket vs Leaky Bucket algorithms"
                ]
            }
        ],
        "frequentQuestions": [
            {
                "id": "start-q1",
                "question": "How do JWT (JSON Web Tokens) work for user authentication? Where should you store them securely on the frontend?",
                "category": "Fullstack Security & Architecture",
                "frequency": "Asked in 90%+ Startup Technical Interviews",
                "difficulty": "Medium",
                "interviewerExpectation": "Header, Payload, Signature breakdown. Security vulnerabilities: XSS vs CSRF, localStorage hazards, and HttpOnly cookies.",
                "modelAnswer": "A JSON Web Token (JWT) consists of three base64url-encoded parts separated by dots: Header (algorithm & token type), Payload (claims: user_id, role, expiration exp), and Signature (HMACSHA256(Header + Payload, secretKey)).\n\nWhen a user logs in, the backend signs the JWT and returns it. The client includes it in subsequent requests via the Authorization: Bearer <token> header.\n\nStorage Security:\n- Storing in localStorage: Highly vulnerable to Cross-Site Scripting (XSS). If any malicious script or third-party npm package executes on your page, it can read localStorage and exfiltrate the token.\n- Optimal Security Pattern: Store the Access Token (short-lived, e.g., 15 mins) in client memory (React state), and store the Refresh Token (long-lived) in an HttpOnly, Secure, SameSite=Strict cookie. Because JavaScript cannot access HttpOnly cookies, XSS attacks cannot steal the refresh token.",
                "keyBulletPoints": [
                    "Structure: Header.Payload.Signature.",
                    "LocalStorage is vulnerable to XSS token theft.",
                    "Best Practice: Short-lived access token in memory + HttpOnly cookie for refresh token."
                ],
                "commonPitfalls": [
                    "Claiming localStorage is completely secure.",
                    "Storing sensitive user passwords or credit card numbers inside the JWT payload (payload is only encoded, not encrypted!)."
                ],
                "followUpQuestions": [
                    "How do you invalidate a JWT token before its expiration if a user logs out?"
                ]
            }
        ],
        "behavioralAndHR": [
            {
                "question": "Why do you want to join an early-stage startup instead of an established corporate giant like Google or TCS?",
                "strategy": "Show hunger for velocity, ownership, breadth of tech stack, and direct product impact.",
                "modelAnswer": "At large corporations, engineers often work on narrow, highly siloed components where their code takes months to reach production. I want to be at a high-growth startup because I thrive on high ownership, rapid iteration, and direct customer feedback. At a startup, if I write code today, it impacts real users tomorrow. I want the breadth of touching the database, the backend, the deployment pipeline, and understanding real business metrics.",
                "starFormat": {
                    "situation": "Built side-project SaaS used by 200 college students.",
                    "task": "Handled frontend, backend, server deployments, and customer support directly.",
                    "action": "Shipped weekly updates based on direct student feedback.",
                    "result": "Discovered that shipping fast and iterating based on real user feedback is where I am most energized."
                }
            }
        ],
        "cheatCodesAndLastMinute": [
            "⚡ Show what you've BUILT. Have your GitHub repos clean and your live demo URLs working.",
            "⚡ Talk about trade-offs: 'We chose PostgreSQL over MongoDB because our orders schema required foreign key constraints and ACID guarantees.'",
            "⚡ Never say 'That was not in the requirements doc'. Startups reward developers who clarify ambiguity proactively."
        ],
        "codingSnippets": [
            {
                "title": "Token Bucket Rate Limiter Skeleton",
                "language": "python",
                "explanation": "Sliding window or token refill algorithm used to prevent API abuse.",
                "code": "import time\n\nclass TokenBucket:\n    def __init__(self, capacity: int, refill_rate: float):\n        self.capacity = capacity\n        self.refill_rate = refill_rate # tokens per second\n        self.tokens = capacity\n        self.last_refill = time.time()\n\n    def allow_request(self, tokens_needed: int = 1) -> bool:\n        now = time.time()\n        elapsed = now - self.last_refill\n        self.tokens = min(self.capacity, self.tokens + elapsed * self.refill_rate)\n        self.last_refill = now\n\n        if self.tokens >= tokens_needed:\n            self.tokens -= tokens_needed\n            return True\n        return False"
            }
        ]
    }
}

def get_cheatsheet_list() -> List[Dict[str, Any]]:
    """Return lightweight summary items for all available company cheatsheets."""
    summaries = []
    for key, data in COMPANY_CHEATSHEETS.items():
        summaries.append({
            "company": data["company"],
            "fullName": data["fullName"],
            "tagline": data["tagline"],
            "badge": data["badge"],
            "brandColor": data["brandColor"],
            "accentGradient": data["accentGradient"],
            "tracksCount": len(data.get("hiringTracks", [])),
            "roundsCount": len(data.get("selectionRounds", [])),
            "frequentQuestionsCount": len(data.get("frequentQuestions", [])),
            "topTracks": [t["name"] for t in data.get("hiringTracks", [])]
        })
    return summaries

def get_company_cheatsheet(company_name: str) -> Dict[str, Any]:
    """Retrieve full company cheatsheet data with fallback."""
    cleaned = company_name.strip()
    # Direct match or case-insensitive match
    for key, val in COMPANY_CHEATSHEETS.items():
        if key.lower() == cleaned.lower():
            return val
    # Fallback to TCS or General
    return COMPANY_CHEATSHEETS.get("TCS", {})
