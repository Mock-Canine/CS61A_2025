(define (ascending? s) 
  (if (or (null? s) (null? (cdr s)))
      #t
      (if (> (car s) (car (cdr s)))
	  #f
	  (ascending? (cdr s)))
))

(define (my-filter pred s) 
  (if (null? s) nil
    (if (pred (car s)) (cons (car s) (my-filter pred (cdr s)))
      (my-filter pred (cdr s)))
))

(define (interleave lst1 lst2) 
    (if (or (null? lst1) (null? lst2)) (append lst1 lst2)
      (cons (car lst1) (interleave lst2 (cdr lst1)))))

(define (no-repeats s) 
  (if (null? s) nil
    (cons (car s)
	  (no-repeats (filter (lambda (x) (not (= (car s) x))) (cdr s))))))
