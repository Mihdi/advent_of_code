#[derive(Debug, Hash, Eq, PartialEq, Clone, Copy)]
pub enum PointClass {
    Real,
    Created,
    Virtual,
}

#[derive(Debug, Hash, PartialEq, Eq, Clone)]
pub struct Point {
    pub i_col: usize,
    pub i_row: usize,
    pub class: PointClass
}
