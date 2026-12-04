Big Data Analytics Practical Programs (Modules 1–5)
📌 Project Overview

This repository contains a collection of Python programs developed as part of the Big Data Analytics Practical Report. It covers five major modules of Big Data Analytics, focusing on data ingestion, distributed storage concepts, NoSQL databases, data warehousing, ETL processing, Apache Spark concepts, and graph-based ranking algorithms.

The main objective of this repository is to understand the fundamental concepts of Big Data technologies through practical Python implementations. Each program demonstrates a specific real-world application of data processing, storage, transformation, analysis, or computation.

All programs are implemented using Python and its built-in standard libraries. The input data required for execution is embedded directly within the respective Python source files. Therefore, users do not need to download or configure external datasets.

The programs automatically generate the necessary input files and output files during execution.

🎯 Project Objectives
Understand the fundamentals of Big Data Analytics and its applications.
Explore different methods of data ingestion and data processing.
Understand Hadoop Distributed File System (HDFS) concepts and MapReduce operations.
Learn NoSQL document database concepts and CRUD operations.
Implement data filtering, transformation, and aggregation techniques.
Understand Hive and Pig concepts used in data warehousing and ETL pipelines.
Explore Apache Spark concepts through practical data analytics applications.
Implement sentiment analysis, fraud detection, PageRank, and TF-IDF algorithms.
Develop practical knowledge of Python-based data processing techniques.
📚 Table of Contents
Module 1 – Data Ingestion and Database Migration
Program 1: Online Shopping Website Data
Program 2: College Student Database Migration
Module 2 – Hadoop HDFS Storage and MapReduce Concepts
Program 1: University Assignment Storage
Program 2: Social Media Hashtag Analysis
Program 3: Telecom CDR Analytics
Module 3 – NoSQL Document Store Concepts
Program 1: Library Management System
Program 2: Student Performance Analysis
Program 3: Dynamic E-Commerce Product Catalog
Program 4: IoT Telemetry and Analytics Platform
Program 5: Multi-Document ACID Asset Management
Module 4 – Hive and Pig ETL Pipelines
Program 1: Employee Salary Analysis Using Hive Concept
Program 2: Sales Data Processing Using Pig Concept
Program 3: Financial Clickstream ETL Pipeline
Program 4: Enterprise Retail Data Warehouse and BI
Module 5 – Spark Analytics and Graph Ranking
Program 1: Movie Review Analysis
Program 2: Website Page Popularity Analysis
Program 3: Real-Time Fraud Detection
Program 4: Intelligent Search Engine and PageRank
Requirements
Installation and Execution
Important Notes
Conclusion
Module 1 – Data Ingestion and Database Migration
Introduction

Data ingestion is the process of collecting data from different sources and transferring it into a storage system for further processing and analysis. In Big Data environments, information can originate from multiple formats, including CSV files, JSON documents, text files, relational databases, and online applications.

Database migration is the process of transferring information from one database system to another while maintaining data consistency and integrity.

This module demonstrates how Python can be used to handle different data formats, perform basic data analysis, and migrate relational database records into a document-oriented format.

Program 1: Online Shopping Website Data

File Name: m1_program1.py

Objective

To demonstrate multi-format data ingestion and basic analytics using an online shopping website scenario.

Technologies Used
Python 3
CSV file handling
JSON data processing
Collections module
Detailed Explanation

Online shopping platforms generate large volumes of data through customer registrations, purchase transactions, and product reviews.

This program demonstrates how different types of e-commerce information can be collected and processed using Python.

The program performs the following operations:

Data Ingestion: Reads customer information from CSV, transaction information from JSON, and customer reviews from a plain-text file.
Customer Segmentation: Groups customers according to their membership categories, such as Gold, Silver, and Bronze.
Demographic Analysis: Calculates the average customer age for each membership category.
Transaction Processing: Identifies successful transactions and calculates the total revenue generated.
Coupon Analysis: Identifies transactions where promotional coupons have been applied.
Sentiment Analysis: Classifies customer reviews into positive and negative categories using basic keyword-based matching.
Expected Output
Customer grouping based on membership categories.
Average age for each membership category.
Total revenue from successful transactions.
Identification of coupon usage.
Positive and negative review counts.
Execution Command
bash
python3 m1_program1.py

Program 2: College Student Database Migration

File Name: m1_program2.py

Objective

To demonstrate the migration of student records from a relational SQLite database into a JSON-based document storage format.

Technologies Used
Python 3
SQLite3
JSON
Detailed Explanation

Relational databases store information in structured tables containing rows and columns. Document-oriented storage systems, on the other hand, represent information as individual documents, commonly using JSON format.

This program demonstrates how structured student records can be migrated from an SQLite database into JSON documents.

The program performs the following operations:

Database Creation: Creates a local SQLite database to store college student information.
Table Creation: Creates a student table containing fields such as student ID, name, department, and CGPA.
Record Insertion: Inserts student information into the relational database.
Data Retrieval: Executes SQL queries to retrieve the stored student records.
Data Conversion: Converts relational database records into JSON objects.
Database Migration: Exports the converted records into a JSON file.

This process demonstrates the basic principles of relational-to-document database migration.

Expected Output
Creation of college_db.sqlite.
Creation and population of the student table.
Export of student records into students.json.
Confirmation of successful migration of all six records.
Execution Command
bash
python3 m1_program2.py

Module 2 – Hadoop HDFS Storage and MapReduce Concepts
Introduction

Apache Hadoop is an open-source framework designed for storing and processing large datasets across distributed computing environments.

Hadoop primarily consists of two important components:

Hadoop Distributed File System (HDFS): A distributed storage system that stores large files across multiple machines and provides fault tolerance through data replication.
MapReduce: A programming model that processes large datasets by dividing computation into mapping and reducing stages.

The Map phase transforms input records into intermediate key-value pairs, while the Reduce phase groups and aggregates values associated with the same keys.

This module demonstrates HDFS-style storage operations and MapReduce-based data aggregation using Python.

Program 1: University Assignment Storage

File Name: program1.py

Objective

To simulate Hadoop Distributed File System operations, including directory creation, file storage, recursive file traversal, and file replication.

Technologies Used
Python 3
OS module
Shutil module
Detailed Explanation

HDFS is designed to store large files across distributed storage nodes. It organizes files into directories and maintains multiple replicas to improve availability and fault tolerance.

This program simulates basic HDFS storage functionality using Python's file-system operations.

The program performs the following operations:

Directory Creation: Creates a university assignment directory structure using the OS module.
File Creation: Generates assignment files inside the appropriate department directory.
Directory Traversal: Uses recursive directory traversal to identify and display stored files.
File Replication: Copies an existing assignment file to create a backup copy.
Storage Management: Demonstrates how files can be organized and accessed through a hierarchical directory structure.

The replication operation represents the basic idea behind HDFS data redundancy, although it does not implement distributed block replication.

Expected Output
Creation of the university assignment directory.
Creation of assignment files.
Display of stored files.
Creation of a backup copy.
Successful storage simulation message.
Execution Command
bash
python3 program1.py

Program 2: Social Media Hashtag Analysis

File Name: program2.py

Objective

To extract hashtags from social media posts and calculate their frequency using the MapReduce programming concept.

Technologies Used
Python 3
Regular Expressions
Collections Counter
Detailed Explanation

Social media platforms generate enormous amounts of unstructured text data. Hashtag analysis helps identify popular topics, trending discussions, and user interests.

MapReduce is an important distributed processing technique used to analyze large volumes of data efficiently.

This program implements the MapReduce workflow through Python.

The program performs the following operations:

Input Processing: Reads a collection of social media posts.
Map Phase: Uses regular expressions to identify hashtags from each post.
Normalization: Converts extracted hashtags into lowercase to maintain consistency.
Key-Value Generation: Represents each extracted hashtag as a key with an occurrence value.
Reduce Phase: Groups identical hashtags and calculates their total frequency.
Result Sorting: Displays hashtags according to their occurrence counts in descending order.
Expected Output
Extraction of 35 hashtag occurrences.
Identification of nine unique hashtags.
Frequency count of each hashtag.
Display of the most frequently occurring hashtags.
Execution Command
bash
python3 program2.py

Program 3: Telecom CDR Analytics

File Name: program3.py

Objective

To analyze Call Detail Records (CDRs), identify dropped calls, and calculate the number of dropped calls associated with each cell tower.

Technologies Used
Python 3
Collections Counter
Detailed Explanation

Telecommunication companies generate large volumes of Call Detail Records whenever customers make or receive phone calls.

CDRs contain important information related to call activity, including call identifiers, cell tower information, and call completion status.

Analyzing these records helps telecom operators monitor network performance and identify areas with poor connectivity.

This program demonstrates basic telecom data analytics.

The program performs the following operations:

CDR Processing: Processes call detail records containing call identifiers, tower identifiers, and call statuses.
Call Filtering: Identifies records marked as dropped calls.
Tower-Based Grouping: Groups dropped calls according to their associated cell tower.
Failure Aggregation: Calculates the number of dropped calls for each tower.
Performance Analysis: Identifies the tower experiencing the highest number of dropped calls.
Expected Output
Total number of CDR records processed.
Total number of dropped calls.
Dropped-call count for each affected tower.
Identification of the tower with the highest dropped-call count.
Execution Command
bash
python3 program3.py

Module 3 – NoSQL Document Store Concepts
Introduction

NoSQL databases are non-relational database systems designed to manage large volumes of structured, semi-structured, and unstructured data.

Unlike traditional relational databases, NoSQL databases provide flexible data models that can accommodate changing application requirements.

Document-oriented databases store information in document formats such as JSON or BSON. Each document can contain different fields and nested data structures.

Popular document databases include MongoDB and CouchDB.

This module demonstrates important NoSQL concepts using Python and JSON files, including CRUD operations, document querying, schema flexibility, IoT analytics, and transaction management.

Program 1: Library Management System

File Name: m3_program1.py

Objective

To demonstrate Create, Read, Update, and Delete (CRUD) operations on a JSON-based document collection.

Technologies Used
Python 3
JSON
Detailed Explanation

CRUD operations are the fundamental operations used to manage records in a database.

In a document-oriented database, information is stored as individual documents rather than traditional relational rows.

This program implements a simple library management system using JSON document storage.

The program performs the following operations:

Create: Creates a collection of book documents containing book identification, title, author, category, and publication year.
Read: Retrieves and displays all available book documents.
Update: Modifies the author information of an existing book document.
Delete: Removes a selected book document from the collection.
Persistence: Saves the modified document collection back into the JSON file.

This program demonstrates how document records can be created, accessed, modified, and deleted.

Expected Output
Creation of Books.json.
Display of all initial book records.
Successful update of the selected book.
Deletion of the specified book.
Updated collection containing three remaining documents.
Execution Command
bash
python3 m3_program1.py

Program 2: Student Performance Analysis

File Name: m3_program2.py

Objective

To store student information in JSON document format, retrieve students based on academic performance, and sort the results.

Technologies Used
Python 3
JSON
Detailed Explanation

Student performance analysis is an important application of educational data analytics.

Document databases provide flexible storage for student-related information and make it convenient to retrieve records based on specific conditions.

This program demonstrates document-based querying and sorting operations.

The program performs the following operations:

Document Creation: Stores student information as JSON documents.
Data Retrieval: Reads the student records from the JSON file.
Conditional Filtering: Selects students whose marks are greater than 80.
Sorting: Arranges selected student records in descending order based on marks.
Result Display: Displays student names and their corresponding academic scores.
Expected Output
List of students scoring above 80 marks.
Student records arranged in descending order.
Total number of selected students.
Execution Command
bash
python3 m3_program2.py

Program 3: Dynamic E-Commerce Product Catalog

File Name: m3_program3.py

Objective

To demonstrate schema flexibility in NoSQL document storage and perform product inventory analysis.

Technologies Used
Python 3
JSON
Detailed Explanation

E-commerce applications manage products belonging to different categories, and each category may contain different attributes.

For example, electronic products may have warranty information, apparel products may have size information, and grocery products may have expiry dates.

Traditional relational database systems generally require predefined table structures, whereas document-oriented databases allow documents to contain different fields.

This program demonstrates the schema flexibility of NoSQL databases.

The program performs the following operations:

Product Document Creation: Stores product details in JSON format.
Flexible Schema Management: Maintains different attributes for products belonging to different categories.
Attribute-Based Filtering: Identifies products containing warranty information.
Category-Based Querying: Retrieves products belonging to the Apparel category.
Inventory Valuation: Calculates the total inventory value by multiplying product prices by their available stock quantities.
Result Display: Displays filtered product information and the total stock valuation.
Expected Output
Display of products containing warranty information.
Display of products belonging to the Apparel category.
Total inventory valuation of 475000.
Execution Command
bash
python3 m3_program3.py

Program 4: IoT Telemetry and Analytics Platform

File Name: m3_program4.py

Objective

To store Internet of Things (IoT) sensor readings in JSON format and calculate statistical measurements from the collected telemetry data.

Technologies Used
Python 3
JSON
Detailed Explanation

The Internet of Things refers to a network of physical devices equipped with sensors and communication technologies that collect and exchange information.

IoT devices continuously generate telemetry data, including temperature, vibration, pressure, humidity, and other operational measurements.

Analyzing this information helps organizations monitor equipment performance and identify unusual operating conditions.

This program demonstrates basic IoT data storage and statistical analysis.

The program performs the following operations:

Telemetry Collection: Stores sensor readings generated by IoT devices.
JSON Document Storage: Represents each sensor reading as a JSON document.
Temperature Analysis: Identifies the maximum recorded temperature.
Average Calculation: Calculates the average temperature across all readings.
Vibration Analysis: Identifies the maximum vibration value.
Statistical Reporting: Displays the calculated sensor statistics.
Expected Output
Maximum temperature.
Average temperature.
Maximum vibration level.
Execution Command
bash
python3 m3_program4.py

Program 5: Multi-Document ACID Asset Management

File Name: m3_program5.py

Objective

To demonstrate atomic balance transfers between multiple portfolio documents and maintain a timestamped transaction audit log.

Technologies Used
Python 3
JSON
Datetime
Detailed Explanation

ACID represents four important properties of reliable transaction processing:

Atomicity: A transaction should be completed entirely or not applied.
Consistency: A transaction should maintain valid data conditions.
Isolation: Concurrent transactions should not interfere with one another.
Durability: Successfully committed transactions should remain stored.

These properties are important in financial applications, banking systems, and asset management platforms.

This program demonstrates an ACID-inspired multi-document balance transfer using JSON files.

The program performs the following operations:

Portfolio Creation: Creates portfolio documents containing portfolio identifiers and account balances.
Transaction Processing: Initiates a transfer between two portfolios.
Debit Operation: Deducts the transfer amount from the source portfolio.
Credit Operation: Adds the same amount to the destination portfolio.
Balance Validation: Maintains the total balance across both portfolios.
Transaction Logging: Generates an audit record containing transaction details and an ISO-formatted timestamp.
Data Persistence: Stores updated portfolio balances and transaction information in JSON files.

The implementation demonstrates transaction concepts but does not provide full database-level ACID guarantees, such as concurrency isolation and crash-safe commits.

Expected Output
Updated source portfolio balance.
Updated destination portfolio balance.
Updated Portfolios.json.
Timestamped transaction entry in Ledger Logs.json.
Execution Command
bash
python3 m3_program5.py

Module 4 – Hive and Pig ETL Pipelines
Introduction

Apache Hive and Apache Pig are technologies associated with the Hadoop ecosystem that simplify large-scale data processing.

Apache Hive is a data warehouse infrastructure that provides an SQL-like language called HiveQL. It allows users to perform filtering, aggregation, grouping, and querying operations on large datasets.

Apache Pig is a high-level data processing platform that uses a scripting language called Pig Latin to perform data transformation and analysis.

ETL stands for Extract, Transform, and Load. It is a data integration process used to collect information from different sources, clean and transform the data, and store it for further analysis.

This module demonstrates HiveQL-style data analysis, Pig-style transformations, clickstream processing, and business intelligence operations using Python.

Program 1: Employee Salary Analysis Using Hive Concept

File Name: hive_program1.py

Objective

To demonstrate employee data storage and salary-based filtering using HiveQL WHERE clause concepts.

Technologies Used
Python 3
CSV
Detailed Explanation

Employee management systems maintain information related to employee identification, department, and salary.

In a data warehouse environment, HiveQL provides SQL-like commands that allow users to retrieve specific records based on filtering conditions.

This program simulates the Hive WHERE clause operation using Python.

The program performs the following operations:

Data Export: Writes employee information into a CSV file.
Data Loading: Reads employee records from the generated CSV file.
Conditional Filtering: Applies a salary condition to select employees earning more than 50000.
Record Display: Displays the employee details that satisfy the filtering condition.

This demonstrates how Hive can be used to query structured employee information.

Expected Output
Employee records with salaries greater than 50000.
Display of matching employee names and salaries.
Execution Command
bash
python3 hive_program1.py

Program 2: Sales Data Processing Using Pig Concept

File Name: pig_program2.py

Objective

To demonstrate Apache Pig LOAD and FILTER operations for processing product sales information.

Technologies Used
Python 3
CSV
Detailed Explanation

Apache Pig is designed to simplify large-scale data processing by providing a high-level scripting environment.

Pig Latin supports operations such as LOAD, FILTER, FOREACH, GROUP, and STORE.

This program demonstrates the basic Pig ETL workflow using Python.

The program performs the following operations:

Data Loading: Creates a CSV file containing product sales information.
Record Reading: Loads the sales records into Python.
Data Filtering: Applies a condition to identify products with sales amounts greater than 10000.
Data Transformation: Extracts the required product information.
Result Display: Displays the filtered high-value sales records.
Expected Output
Identification of products with sales amounts above 10000.
Display of product names and their sales values.
Execution Command
bash
python3 pig_program2.py

Program 3: Financial Clickstream ETL Pipeline

File Name: pig_program3.py

Objective

To implement an ETL pipeline for processing web server logs, filtering invalid traffic, anonymizing IP addresses, and generating clean clickstream data.

Technologies Used
Python 3
Regular Expressions
Hashlib
CSV
Detailed Explanation

Clickstream data represents the sequence of actions performed by users while browsing a website.

Web servers generate log files containing information such as client IP addresses, HTTP methods, requested URLs, response status codes, and browser details.

Analyzing clickstream information helps organizations understand user behavior, website performance, and application usage patterns.

However, raw web logs may contain crawler traffic, unsuccessful requests, and sensitive information.

This program demonstrates an ETL pipeline to clean and transform raw web server logs.

The program performs the following operations:

Extract: Reads raw web server log entries.
Parsing: Uses regular expressions to extract IP addresses, HTTP methods, requested URLs, response codes, and user-agent information.
Filtering: Retains successful HTTP responses and removes error responses.
Crawler Removal: Excludes requests originating from automated bots and web crawlers.
Anonymization: Uses the SHA-256 hashing algorithm to transform IP addresses into hashed values.
Transformation: Converts the filtered log information into a structured format.
Load: Exports the cleaned clickstream records into a CSV file.

This process demonstrates the importance of data cleaning, privacy-aware processing, and structured data transformation in analytics systems.

Expected Output
Extraction of web log information.
Removal of unsuccessful requests.
Exclusion of bot-generated traffic.
Generation of hashed IP addresses.
Creation of clickstream_clean.csv containing clean records.
Execution Command
bash
python3 pig_program3.py

Program 4: Enterprise Retail Data Warehouse and BI

File Name: hive_program4.py

Objective

To perform retail sales analysis using data warehouse aggregation, category-based grouping, monthly revenue calculation, and cumulative revenue analysis.

Technologies Used
Python 3
Collections defaultdict
Detailed Explanation

A data warehouse is a centralized storage system designed for analytical processing and business intelligence.

Organizations use data warehouses to combine business information and generate meaningful insights for decision-making.

Retail companies generate sales information across different months, product categories, and geographical regions.

This program demonstrates important data warehouse operations through Python.

The program performs the following operations:

Sales Data Processing: Processes retail sales information.
Monthly Aggregation: Groups sales records according to month and calculates total monthly revenue.
Category Aggregation: Groups records based on product categories and calculates category-wise revenue.
Regional Analysis: Organizes sales information that can be analyzed across different business regions.
Cumulative Aggregation: Calculates rolling cumulative revenue by adding each month's revenue to the previous total.
Business Intelligence: Displays aggregated results that can help organizations understand sales performance.
Expected Output
Monthly revenue for January, February, and March.
Revenue grouped by product category.
Rolling cumulative revenue.
Aggregated retail sales information.
Execution Command
bash
python3 hive_program4.py

Module 5 – Spark Analytics and Graph Ranking
Introduction

Apache Spark is an open-source distributed computing framework designed for high-speed processing of large datasets.

Spark supports multiple workloads, including batch processing, streaming analytics, machine learning, and graph processing.

Its in-memory computation capabilities allow many analytical operations to execute efficiently compared with traditional disk-intensive processing approaches.

Spark provides several important libraries:

Spark Core: Provides distributed task scheduling and execution.
Spark SQL: Supports structured data processing and SQL queries.
Structured Streaming: Supports processing of continuously arriving data.
MLlib: Provides machine learning algorithms.
GraphX: Provides graph computation and analysis.

This module demonstrates Spark-related analytical concepts using standalone Python implementations. It covers sentiment analysis, website popularity, fraud detection, and search ranking.

Program 1: Movie Review Analysis

File Name: spark_program1.py

Objective

To perform sentiment classification on movie reviews and identify positive and negative opinions using keyword-based text analysis.

Technologies Used
Python 3
CSV
Detailed Explanation

Sentiment analysis is a Natural Language Processing (NLP) technique used to identify the emotional tone or opinion expressed in textual information.

Movie review platforms contain large amounts of user-generated text. Analyzing these reviews helps identify audience satisfaction and opinions about movies.

This program implements a basic rule-based sentiment classification approach.

The program performs the following operations:

Review Collection: Stores movie reviews in a CSV file.
Text Processing: Reads and processes the review text.
Keyword Matching: Compares review words against predefined positive and negative keyword collections.
Sentiment Classification: Classifies reviews based on the presence of matching sentiment keywords.
Aggregation: Calculates the total number of positive and negative reviews.
Result Display: Displays the final sentiment distribution.
Expected Output
Total positive reviews: 7.
Total negative reviews: 3.
Execution Command
bash
python3 spark_program1.py

Program 2: Website Page Popularity Analysis

File Name: spark_program2.py

Objective

To analyze website page-visit records, calculate the frequency of page visits, and identify the most popular web pages.

Technologies Used
Python 3
Collections Counter
Detailed Explanation

Website popularity analysis helps organizations understand how users interact with different pages of a website.

Web applications generate clickstream records whenever users visit pages or interact with website resources.

Processing these records allows organizations to identify popular pages and understand user navigation patterns.

This program demonstrates a MapReduce-style aggregation approach for website analytics.

The program performs the following operations:

Event Collection: Processes website page-visit events.
Page Grouping: Groups visit records according to their respective URLs.
Frequency Calculation: Counts the total number of visits for each page.
Ranking: Sorts website pages based on their visit frequency.
Top-N Analysis: Identifies the five most frequently visited pages.
Result Display: Displays the page URLs along with their visit counts.
Expected Output
Total page-visit counts.
Top five most visited website pages.
Ranking of pages based on popularity.
Execution Command
bash
python3 spark_program2.py

Program 3: Real-Time Fraud Detection

File Name: spark_program3.py

Objective

To calculate customer transaction risk scores by combining transaction velocity, geographical distance, and transaction amount thresholds.

Technologies Used
Python 3
Math
Datetime
Detailed Explanation

Financial institutions process a large number of transactions every second. Detecting suspicious activities quickly is important for preventing financial fraud.

Fraud detection systems analyze transaction patterns and identify unusual activities based on different risk indicators.

This program demonstrates a multi-factor fraud detection approach.

The program uses three major analytical concepts:

1. Transaction Velocity Analysis

Transaction velocity refers to the frequency of transactions performed by a customer within a specific time period.

An unusually high number of transactions within a short interval may indicate suspicious activity.

2. Geographical Distance Analysis

The Haversine formula calculates the geographical distance between two locations using their latitude and longitude coordinates.

This helps identify transactions occurring at geographically distant locations within a short period.

3. Transaction Amount Analysis

Transaction amounts are compared against predefined customer spending limits. Transactions exceeding the configured threshold contribute to the risk score.

The program performs the following operations:

Processes customer transaction records.
Groups transactions according to customer identification.
Evaluates transaction activity.
Calculates geographical distance using the Haversine formula.
Checks transaction amounts against customer limits.
Assigns risk points based on suspicious conditions.
Calculates the final customer risk score.
Generates fraud alerts when the configured risk threshold is reached.
Expected Output
Customer identification.
Calculated fraud risk score.
Fraud alert status.
List of transactions associated with the evaluated customer.
Execution Command
bash
python3 spark_program3.py

Program 4: Intelligent Search Engine and PageRank

File Name: spark_program4.py

Objective

To develop an intelligent document search engine that combines PageRank link authority and TF-IDF keyword relevance to rank search results.

Technologies Used
Python 3
Math
Regular Expressions
Detailed Explanation

Search engines retrieve relevant documents based on user search queries.

A good search engine should consider not only the presence of search keywords but also the importance and authority of each document.

This program combines two important information retrieval algorithms: PageRank and TF-IDF.

1. PageRank Algorithm

PageRank is a link-analysis algorithm originally developed to estimate the importance of web pages.

It evaluates document importance based on the structure of hyperlinks connecting different documents.

A document receiving links from important documents may receive a higher PageRank score.

The algorithm uses an iterative computation process with a damping factor to calculate document authority.

This program uses a damping factor of 0.85 and redistributes rank from dangling nodes, which are documents without outgoing links.

2. TF-IDF Algorithm

TF-IDF stands for Term Frequency–Inverse Document Frequency.

It is an information retrieval technique used to measure the importance of a word within a document relative to a collection of documents.

It consists of two major components:

Term Frequency (TF): Measures how frequently a search term appears in a document.
Inverse Document Frequency (IDF): Measures how rare or informative a term is across the document collection.

Words that appear frequently in a particular document but less frequently across the entire collection can receive higher TF-IDF scores.

3. Hybrid Ranking

The program combines normalized TF-IDF relevance and PageRank authority to generate a final document ranking.

The hybrid ranking formula is:

Hybrid Score = (0.6 × TF-IDF Score) + (0.4 × PageRank Score)

This approach considers both textual relevance and document importance.

The program performs the following operations:

Creates a collection of text documents.
Defines a directed hyperlink graph connecting the documents.
Calculates PageRank scores iteratively.
Handles dangling nodes through rank redistribution.
Extracts search terms from documents.
Calculates TF-IDF relevance scores.
Normalizes the ranking scores.
Combines relevance and authority scores.
Sorts all documents according to their final hybrid ranking scores.
Expected Output
PageRank score for each document.
TF-IDF relevance score.
Combined hybrid ranking score.
All eight documents arranged in descending order of search relevance.
Execution Command
bash
python3 spark_program4.py

Requirements
Software Requirements

The following software is required to execute the programs:

Operating System: Ubuntu Linux or Ubuntu through Windows Subsystem for Linux (WSL).
Programming Language: Python 3.8 or higher.
Version Control: Git.
Code Editor: Visual Studio Code, PyCharm, or any text editor.
Python Libraries

All programs use Python's built-in standard library modules.

The following modules are used throughout the project:

csv – Reading and writing CSV files.
json – Reading and writing JSON documents.
sqlite3 – Relational database creation and operations.
os – Directory and file-system operations.
shutil – File copying and backup operations.
re – Regular expression-based text processing.
collections – Data grouping, counting, and aggregation.
datetime – Date and time processing.
hashlib – SHA-256 hashing and anonymization.
math – Mathematical calculations and geographical distance computation.

Note: No additional third-party Python packages are required.

Installation and Execution
Step 1: Update Ubuntu Packages

Open the Ubuntu terminal and execute:

bash
sudo apt update

Step 2: Install Python and Git
bash
sudo apt install -y python3 git

Step 3: Verify Python Installation
bash
python3 --version


Ensure that Python 3.8 or a newer version is installed.

Step 4: Clone the Repository

Replace the repository URL with your actual GitHub repository URL.

bash
git clone https://github.com/<your-username>/<your-repo-name>.git

Step 5: Navigate to the Project Directory
bash
cd <your-repo-name>

Step 6: Execute the Programs

Run the required Python program using the following command format:

bash
python3 <filename>.py


For example:

bash
python3 m1_program1.py


To execute another program:

bash
python3 spark_program4.py

Step 7: Verify the Output

After successful execution:

Check the console output for calculated results and confirmation messages.
Check the project directory for automatically generated files.
Open generated CSV and JSON files to inspect the processed information.
Verify SQLite database creation where applicable.
Important Notes
Self-Contained Programs: All programs contain their sample input information directly in the Python source code. External datasets are not required.
Automatic File Generation: Programs automatically create their required input and output files when executed.
No External Dependencies: The project uses only Python's built-in standard library. Installing Hadoop, Spark, Hive, Pig, or MongoDB is not necessary to execute these standalone simulations.
Standalone Implementations: Hadoop, MapReduce, NoSQL, Hive, Pig, and Spark concepts are demonstrated through equivalent Python-based processing techniques rather than actual distributed cluster deployments.
Output Storage: Generated files are stored in the current working directory unless a different path is specified in the source code.
Database Operations: SQLite is used for relational database operations, while JSON files demonstrate document-oriented storage concepts.
Execution Environment: The programs can be executed independently. There is no requirement to execute all modules in a particular order.
Data Persistence: Generated files may remain in the project directory after execution. Re-running programs can overwrite files with the same names.
Learning Outcomes

After completing all five modules, students will be able to:

Understand different data ingestion techniques and data formats.
Perform basic data cleaning, transformation, and aggregation.
Understand distributed storage concepts and file replication.
Apply MapReduce principles to text and record-based datasets.
Perform CRUD operations using document-oriented storage.
Understand schema flexibility in NoSQL databases.
Perform basic IoT telemetry and statistical analysis.
Understand ACID transaction properties and audit logging.
Apply SQL-like filtering and aggregation techniques.
Understand ETL workflows and data warehouse concepts.
Perform clickstream processing and data anonymization.
Implement sentiment analysis and popularity ranking.
Calculate geographical distances using the Haversine formula.
Understand PageRank and TF-IDF algorithms.
Develop hybrid document-ranking techniques.
Conclusion

This Big Data Analytics Practical Project provides hands-on experience with the fundamental technologies and concepts used in modern data processing systems.

The five modules cover a wide range of topics, beginning with data ingestion and database migration, followed by distributed storage and MapReduce concepts, NoSQL document processing, Hive and Pig-based ETL operations, and advanced analytics inspired by Apache Spark.

Each program demonstrates how Python can be used to implement important Big Data processing techniques through practical examples.

The project also provides an understanding of real-world applications such as e-commerce analytics, telecom network monitoring, student performance evaluation, IoT telemetry analysis, financial transaction monitoring, website popularity analysis, and intelligent search engines.

Overall, this repository serves as a practical learning resource for understanding Big Data Analytics concepts and developing foundational skills in data engineering, data processing, and analytical computing.

Developed as part of the Big Data Analytics Practical Coursework.

Language: Python 3
Platform: Ubuntu Linux / WSL
Modules Covered: 1 to 5
Total Programs: 18
Dependencies: Python Standard Library Only
