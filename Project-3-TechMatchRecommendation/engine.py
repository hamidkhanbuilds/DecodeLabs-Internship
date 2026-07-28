import math
import pandas as pd


def load_dataset(filepath="raw_skills.csv"):
    df = pd.read_csv(filepath)
    df["skills"] = df["skills"].str.lower().str.strip()
    return df


def build_vocabulary(df):
    terms = set()
    for row in df["skills"]:
        for term in row.split():
            terms.add(term.strip())
    return sorted(terms)


def compute_tf(skilllist, vocab):
    total = len(skilllist)
    return [skilllist.count(t) / total if total > 0 else 0 for t in vocab]


def compute_idf(df, vocab):
    numdocs = len(df)
    result = []
    for term in vocab:
        docs = sum(1 for row in df["skills"] if term in row.split())
        result.append(math.log(numdocs / docs) if docs > 0 else 0)
    return result


def build_tfidf_matrix(df, vocab, idf):
    matrix = []
    for _, row in df.iterrows():
        skilllist = row["skills"].split()
        tf = compute_tf(skilllist, vocab)
        matrix.append([tf[i] * idf[i] for i in range(len(vocab))])
    return matrix


def build_user_vector(userskills, vocab, idf):
    cleaned = [s.lower().strip().replace(" ", "_") for s in userskills]
    tf = compute_tf(cleaned, vocab)
    return [tf[i] * idf[i] for i in range(len(vocab))]


def cosine_similarity(va, vb):
    dot = sum(a * b for a, b in zip(va, vb))
    maga = math.sqrt(sum(a ** 2 for a in va))
    magb = math.sqrt(sum(b ** 2 for b in vb))
    if maga == 0 or magb == 0:
        return 0.0
    return dot / (maga * magb)


def get_recommendations(userskills, df, topn=3):
    vocab = build_vocabulary(df)
    idf = compute_idf(df, vocab)
    matrix = build_tfidf_matrix(df, vocab, idf)
    uservector = build_user_vector(userskills, vocab, idf)

    scored = []
    for idx, rolevector in enumerate(matrix):
        score = cosine_similarity(uservector, rolevector)
        roleskills = df.iloc[idx]["skills"].split()
        cleaned = [s.lower().strip().replace(" ", "_") for s in userskills]
        matched = [s for s in cleaned if s in roleskills]
        scored.append({
            "role": df.iloc[idx]["job_role"],
            "score": round(score, 4),
            "matched_skills": matched,
            "total_role_skills": len(roleskills)
        })

    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:topn]
