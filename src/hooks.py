import sys
def hooks(niche="creator"):
    niche=(niche or "creator").strip() or "creator"
    return [f"Stop scrolling, {niche} owners",f"3 mistakes {niche} makes",f"POV: {niche} finally works"]
if __name__=="__main__":
    print("\n".join(hooks(sys.argv[1] if len(sys.argv)>1 else "creator")))
