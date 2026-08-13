print('== AI Engineer path: Sentiment Analyzal ==')


positive_words = ['good', 'great','awesome','nice', 'love', 'excellent','happy', 'safe', 'fast', 'profit']
negative_words = ['bad', 'terrible', 'slow','scam', 'lose', 'sad', 'hate', 'broken', 'fail', 'error']

while True:
    print('\n------------------------------------------------')
    user_input = input("Type a review/comment(or type 'exit'):").strip().lower()
    if user_input == 'exit':
        print('Closing the sentiment Analyzal, Goodbye')
        break
    if not user_input:
        print('Type something for the AI to analyze')
        continue
    # it breaks the individual sentence into text word
    words_in_text = user_input.split()
    
    positive_score = 0
    negative_score = 0
    # loops trough word the user type and calculate the score
    for word in words_in_text:
        clean_word = word.strip(".,/!?'")
        
        if clean_word in positive_words:
         positive_score += 1 
        elif clean_word in negative_words:
         negative_score += 1
        
    #determine the final AI Verdict
    print('\n==AI  Analysis Result==')
    print(f'Positive point: {positive_score} | Negative point: {negative_score}')
    if positive_score > negative_score:
        print("Verdict: POSITIVE 😊")
    elif negative_score > positive_score:
        print('Verdict: NEGATIVE 😡 ')
    else:
      print('Verdict: NEUTRAL 😐 ')