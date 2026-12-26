# Counting a shared prime once

Under the input and notation of [ShiftedSquare](ShiftedSquare.md), replace 26 in α by 22. This gives Q ≤ 0.243923 m² + o(a²) and L ≤ 0.952535 m + o(a).

For each selected crossing i at x use separate thresholds W_j=b_j/2^y₀ for j=i,i+1. Both lie between 2^(x−y₀−1) and 2^(x−y₀+1) by the last crossing property. Thus each row has a fixed classification across windows. Use the same definitions of exceptional and multiple introductions at its own threshold. Take W=max(W_i,W_{i+1}) in additive errors.

In the absence of multiple introductions the coefficients on p,p',p'' can be taken as

    1 if exceptional else 2,    6 if next exceptional else 4,    4.

For an exceptional first row the proof in Case 1 there gives b ≤ f+2f'+f'' up to errors, as required. Otherwise rad(KX)≤K·2^W since either the base divides J or its log is at most W. In the radical estimate for (2) count these factors jointly and retain the factor D on the large side DX². With d=log D and R as there, this gives

    (1−η)(d+2H) ≤ d+k+d'+R+W+f+f'+max(H,f'')+2+Z.

Here d≤b, H≤b. Cancel d. For an ordinary next row d'+R≤f'+W, otherwise d'+R≤2f'+f''+1+mW as before. Substituting H≥b−f+k−1 after separating H≥f'' and H<f'' gives respectively for ordinary and exceptional next rows

    b ≤ 2f+2f'+f'' + error,     b ≤ 2f+3f'+f'' + error,

where error ≤ 3ηb+(m+2)W+Z+5. Normalise as before. Each p_j now has total integrated coefficient at most max(1+6,2+4)+4=11. For the extra introductions shift the high threshold by one more bit. The integration and limits are unchanged apart from α.

[Lean](SharedPrime.lean) checks the weaker scalar case and coefficient arithmetic. [Controls](check_shared.py) replay the elimination and synthetic charges and enclose both constants. The global deduction is a written argument.
