# Machine Learning Fundamentals — Conceptual Notes

![Machine Learning Fundamentals Board](ml_fundamentals_board.jpeg)

---

## 1. AI, Machine Learning, Deep Learning & Data Science

* **Artificial Intelligence (AI):** A broad field focused on building smart applications that can perform tasks without continuous human intervention.
  * *Examples:* Self-driving cars, Netflix/YouTube recommendation engines, Alexa/Siri voice assistants.
* **Machine Learning (ML):** A subset of AI that provides statistical tools and algorithms to analyze, visualize, predict, and forecast patterns from structured data without being explicitly programmed for every rule.
  * *Examples:* House price prediction, email spam detection, customer churn prediction.
* **Deep Learning (DL):** A subset of ML that mimics the human brain using **Multi-Layered Neural Networks** (Input Layer, multiple Hidden Layers, and Output Layer) to automatically learn complex patterns from large, unstructured datasets.
  * *Examples:* Face recognition, medical X-ray image diagnosis, ChatGPT/Gemini language models, object detection in self-driving cars.
* **Data Science:** An interdisciplinary field that uses AI, ML, DL, statistics, data cleaning, exploratory data analysis (EDA), and domain knowledge to extract actionable insights and solve business problems.
  * *Example:* Analyzing an e-commerce company's sales data to find why customer retention dropped and building an ML model to predict future sales.

---

## 2. Types of Machine Learning Techniques

### A. Supervised Machine Learning
Trained on **labeled data** where both **Independent Features (Inputs)** and the **Dependent/Output Feature (Target)** are known.

#### 1. Regression
* Used when the output/dependent feature is **continuous** (any numerical value within a range).
* **Example (House Price Prediction):**
  * *Independent Features (Inputs):* `Size of House` (sq. ft.), `# of Rooms`
  * *Dependent Feature (Output):* `Price` (Continuous numerical value)
  * *Sample Data:* `(5000 sq. ft., 5 rooms) -> 450K` | `(6000 sq. ft., 6 rooms) -> 500K`
* **Key Algorithms:** Linear Regression, Ridge & Lasso Regression, ElasticNet.

#### 2. Classification
* Used when the output/dependent feature is **categorical / discrete** (fixed classes/labels).
* **Binary Classification (2 Classes):**
  * *Example (Student Result Prediction):* Predicting `Pass` or `Fail` based on `No. of Study Hours` and `No. of Play Hours`.
  * *Sample Data:* `(7 study hrs, 3 play hrs) -> Pass` | `(2 study hrs, 6 play hrs) -> Fail`
* **Multiclass Classification (More than 2 Classes):**
  * *Example:* Predicting `Pass`, `Fail`, or `Maybe` (or classifying emails into `Primary`, `Social`, `Promotions`).
* **Key Algorithm:** Logistic Regression.

#### 3. Algorithms Used for Both Regression & Classification
* Decision Tree, Random Forest, AdaBoost, XGBoost.

---

### B. Unsupervised Machine Learning
Trained on **unlabeled data** (there is no output/target column). The algorithm explores the data on its own to find hidden structures and group similar data points together (**Clustering**).

* **Example (E-Commerce Customer Segmentation):**
  * *Input Features:* `Salary` and `Spending Score (1–10)` (No target column).
  * *Sample Data:* `(Salary: 20,000, Spending Score: 9)` vs. `(Salary: 45,000, Spending Score: 2)`.
  * *Outcome:* The model groups customers into distinct **Clusters** (e.g., High Salary + Low Spending, Low Salary + High Spending, High Salary + High Spending) so the company can send targeted discount emails to specific groups.
* **Key Algorithms:** K-Means Clustering, Hierarchical Clustering, DBSCAN Clustering.

---

### C. Reinforcement Learning
A **trial-and-error** learning approach where an agent interacts with an environment, receives rewards for correct actions and penalties for mistakes, and gradually learns the optimal behavior.

* **Examples:**
  * A **baby learning to walk**—falling down (penalty) and adjusting balance to take steps (reward).
  * **Self-driving cars** learning lane discipline or **AI agents** mastering Chess/Video Games through millions of practice rounds.

---

## 3. Equation of a Line, 3D Plane & $n$-Dimensional Hyperplane

### 2D Line Equations
* **Slope-Intercept Form:**
  $$y = mx + c \quad \text{(also written in statistics as } y = \beta_0 + \beta_1 x \text{)}$$
  where $m$ = slope of the line and $c$ = y-intercept.
* **General Linear Form:**
  $$ax + by + c = 0 \implies y = \left(-\frac{a}{b}\right)x - \left(\frac{c}{b}\right)$$
  Here, slope $m = -\frac{a}{b}$ and intercept $= -\frac{c}{b}$.
* **Machine Learning Vector Form (2D):**
  $$w_1x_1 + w_2x_2 + b = 0 \implies w^T x + b = 0$$
  where $x_1, x_2$ are input features, $w_1, w_2$ are weights, and $b$ is the bias/intercept.

### 3D Plane & $n$-Dimensional Hyperplane
* **3D Plane (3 Features):**
  $$w_1x_1 + w_2x_2 + w_3x_3 + b = 0$$
* **$n$-Dimensional Hyperplane ($\pi$):** When a dataset has $n$ features ($x_1, x_2, \dots, x_n$), the flat decision surface separating data points is called a **Hyperplane**:
  $$w_1x_1 + w_2x_2 + w_3x_3 + \dots + w_nx_n + b = 0 \implies w^T x + b = 0$$
* **Vector Representation & Why Transpose ($w^T$)?**
  $$w = \begin{bmatrix} w_1 \\ w_2 \\ \vdots \\ w_n \end{bmatrix}, \quad x = \begin{bmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{bmatrix}$$
  Since both $w$ and $x$ are column vectors of size $(n \times 1)$, they cannot be multiplied directly. Taking the **transpose** $w^T = \begin{bmatrix} w_1 & w_2 & \dots & w_n \end{bmatrix}$ changes its shape to $(1 \times n)$, enabling matrix multiplication:
  $$w^T x = w_1x_1 + w_2x_2 + \dots + w_nx_n$$

### Hyperplane Passing Through the Origin $(0,0)$
* If the plane passes through the origin, the intercept $b = 0$, so the equation becomes:
  $$w^T x = 0$$
* Using the dot product formula $w \cdot x = w^T x = \Vert{}w\Vert{}\Vert{}x\Vert{}\cos\theta = 0$, since $\Vert{}w\Vert{} \neq 0$ and $\Vert{}x\Vert{} \neq 0$,
