movies={"Interstellar":{"sci-fi","drama","adventure"},"The Martian":{"sci-fi","drama","adventure"},"Inception":{"sci-fi","thriller","action"},"Titanic":{"romance","drama"},"The Notebook":{"romance","drama"},"John Wick":{"action","thriller"},"Finding Nemo":{"animation","family","adventure"}}
print("Available:",", ".join(movies))
liked=input("Movie you like: ").strip()
if liked not in movies: print("Movie not in sample dataset.")
else:
    scores=[]
    for title,genres in movies.items():
        if title==liked: continue
        union=movies[liked]|genres
        score=len(movies[liked]&genres)/len(union)
        scores.append((score,title))
    print("Recommendations:")
    for score,title in sorted(scores,reverse=True)[:3]: print(title,f"({score:.0%} similarity)")
