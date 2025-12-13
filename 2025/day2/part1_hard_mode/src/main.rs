 use std::num::ParseIntError;
 use std::cmp::{max};
 use std::fs;
 
 #[allow(dead_code)]
 #[inline]
 fn decompose_raw_word(word: &str) -> Result<(u128, u128), ParseIntError>
 {
     let word_len = word.len();
 
     // getting the word's prefix    
     let word_prefix_len = word_len / 2;
     let word_prefix = &word[..word_prefix_len];
     let word_suffix = &word[word_prefix_len..];
 
     let word_prefix_as_int: u128 = word_prefix.parse()?;
     let word_suffix_as_int: u128 = word_suffix.parse()?;
 
     Ok((word_prefix_as_int, word_suffix_as_int))
 }
 
 #[inline]
 fn decompose_word(word: u128) -> (u128, u128)
 {
     let word_len = 1 + f32::log10(word as f32).floor() as u128;
 
     // getting the word's prefix    
     let word_prefix_len = word_len / 2;
     let mask = 10_u128.pow((word_prefix_len + (word_len & 1)) as u32);
 
     let word_prefix = word / mask;
     let word_suffix = word % mask;
 
     (word_prefix, word_suffix)
 }
 
 fn duplicate(n: u128) -> u128
 {
     let exponent: u32 = 1 + f32::log10(n as f32).floor() as u32; 
     n * 10_u128.pow(exponent) + n
 }
 
 fn get_lower_bound_prefix(word: &str) -> Result<u128, ParseIntError>
 {
     let word_len = word.len();
     let word = word.parse()?;
 
     let (word_prefix, _word_suffix) = decompose_word(word);
 
     // getting the bound prefix length
     let bound_len = word_len + (word_len & 1); // add one if odd without jump
     let bound_prefix_len = bound_len / 2; 
 
     // finding the lower bound
     let smallest_possible_prefix = 10_u128.pow(bound_prefix_len as u32 - 1);
     let lower_bound_prefix = max(
         smallest_possible_prefix,
         word_prefix
     );
 
     // finally, we need to skip this suffix if the suffix is too small
     let out = lower_bound_prefix + (duplicate(lower_bound_prefix) < word) as u128;
     Ok(out)
 }
 
 fn get_upper_bound_prefix(word: &str) -> Result<u128, ParseIntError>
 {
     let word_len = word.len();
     let word = word.parse()?;
 
     let is_len_odd = (word_len & 1) as u128;
 
     let odd_prefix = (10_u128.pow((word_len / 2) as u32) - 1) as u128;
 
     let even_prefix ={
         let (word_prefix, _word_suffix) = decompose_word(word);
         word_prefix - (duplicate(word_prefix) > word) as u128
     };
 
     let odd_term = is_len_odd * odd_prefix;
     let even_term = even_prefix * (is_len_odd ^ 1);
 
     let prefix = odd_term + even_term;
 
     Ok(prefix)
 }
 
 fn solve_boundary_pair(boundaries: (&str, &str)) -> Result<u128, ParseIntError> {
     let lower_bound = get_lower_bound_prefix(boundaries.0)?;
     let upper_bound = get_upper_bound_prefix(boundaries.1)?;
 
     let out = (lower_bound..=upper_bound)
         .map(|prefix| duplicate(prefix))
         .sum()
     ;
 
     Ok(out)
 }
 
 
 fn main(){
     let result: u128 = fs::read_to_string("../data.csv")
         .expect("failed to read file")
         .split(",")
         .map(
             |single_bound| {
                 single_bound.split('-')
             }
         )
         .map(|mut bound_pair|{
             let lower_bound = bound_pair.next().unwrap();
             let upper_bound = bound_pair.next().unwrap();  
 
             solve_boundary_pair(
                 (lower_bound, upper_bound)
             ).expect("parsing should have succeeded") as u128          
         })
         .sum()
     ;
 
     println!("result is {:?}", result);
 }