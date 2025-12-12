use std::collections::HashMap;
use rayon::prelude::*;

use std::cmp::{min, max};
use std::collections::HashSet;
use std::io;
use std::fs::File;
use std::io::prelude::*;
use std::env;

use day9part2::gen_image::*;
use day9part2::point::*;

#[derive(Debug)]
struct Rectangle {
    point_a_index: usize,
    point_b_index: usize,
    area: usize,
}

fn get_points_from_csv(filename: &str) -> std::io::Result<Vec<Point>>
{
    let mut file = File::open(filename)?;
    let mut contents = String::new();

    file.read_to_string(&mut contents)?;

    let data: Vec<Point> = contents
        .split("\n")
        .map(|line| line.split(","))
        .map(|mut p| {
            (
                p.next().expect("invalid input"),
                p.next().expect("invalid input")
            )
        })
        .map(|(x, y)| {
            (
                x.parse().expect("parsing shouldn't fail"),
                y.parse().expect("parsing shouldn't fail")
            )
        })
        .map(|(i_col, i_row)| {
            Point {
                i_col,
                i_row,
                class: PointClass::Real,
            }
        })
        .collect()
    ;

    Ok(data)
}

fn remove_sparcity_from_points(
    points: &Vec<Point>
) -> Vec<Point>
{
    let mut i_cols = HashSet::new();
    let mut i_rows = HashSet::new();

    for p in points {
        let i_col = p.i_col;
        let i_row = p.i_row;

        i_cols.insert(i_col);
        i_rows.insert(i_row);
    }

    let mut i_cols: Vec<usize> = i_cols.into_iter().collect();
    let mut i_rows: Vec<usize> = i_rows.into_iter().collect();

    i_cols.sort();
    i_rows.sort();

    let mut i_col_mapper = HashMap::with_capacity(i_cols.len());
    let mut i_row_mapper = HashMap::with_capacity(i_cols.len());

    for (i, v) in i_cols.iter().enumerate() {
        i_col_mapper.insert(v, 2*i+1);
    }

    for (i, v) in i_rows.iter().enumerate() {
        i_row_mapper.insert(v, 2*i+1);
    }

    points
        .iter()
        .map(|p| Point {
            i_col: i_col_mapper.get(&p.i_col).expect("we just inserted it").clone(),
            i_row: i_row_mapper.get(&p.i_row).expect("we just inserted it").clone(),
            class: p.class,
        })
        .collect()

}

fn compute_border_points(
    points: &Vec<Point>
) -> HashSet<Point>
{
    let mut out = HashSet::new();
    for (i_current, current_point) in points.iter().enumerate() {
        out.insert(current_point.clone());

        let i_next = if i_current + 1 == points.len() {
            0
        } else {
            i_current + 1
        };

        let next_point = &points[i_next];

        if current_point.i_col == next_point.i_col {
            let min_i_row = min(current_point.i_row, next_point.i_row) + 1;
            let max_i_row = max(current_point.i_row, next_point.i_row);

            for i_row in min_i_row..max_i_row {
                out.insert(Point {
                    i_row,
                    i_col: current_point.i_col,
                    class: PointClass::Created,
                });
            }
        }

        if current_point.i_row == next_point.i_row {
            let min_i_col = min(current_point.i_col, next_point.i_col) + 1;
            let max_i_col = max(current_point.i_col, next_point.i_col);

            for i_col in min_i_col..max_i_col {
                out.insert(Point {
                    i_col,
                    i_row: current_point.i_row,
                    class: PointClass::Created,
                });
            }
        }
    }

    out
}

fn get_max_coordinates(points: &Vec<Point>) -> (usize, usize)
{
    let found = points
        .par_iter()
        .map(|p| (p.i_col, p.i_row))
        .reduce(
            ||  (0, 0),
            |acc, e| {
                let i_col = max(acc.0, e.0);
                let i_row = max(acc.1, e.1);

                (i_col, i_row)
            }
        )
    ;

    (found.0 + 1, found.1 + 1)
}

fn compute_rectangle_area(corner_a: &Point, corner_b: &Point) -> usize
{
    let a_col = corner_a.i_col as i64;
    let a_row = corner_a.i_row as i64;

    let b_col = corner_b.i_col as i64;
    let b_row = corner_b.i_row as i64;

    let raw_diff_col = a_col - b_col;
    let raw_diff_row = a_row - b_row;

    let abs_diff_col = 1 + raw_diff_col.abs() as usize;
    let abs_diff_row = 1 + raw_diff_row.abs() as usize;

    let out = abs_diff_col * abs_diff_row;

    out
}

fn generate_all_rectangles_in_order(points: &Vec<Point>) -> Vec<Rectangle>
{
    let mut out = Vec::with_capacity(points.len() * points.len());

    for point_a_index in 0..points.len() {
        for point_b_index in (point_a_index+1)..points.len(){
            if point_a_index == point_b_index {
                continue;
            }

            let area = compute_rectangle_area(
                &points[point_a_index],
                &points[point_b_index],
            );

            let rectangle = Rectangle {
                point_a_index,
                point_b_index,
                area,
            };

            out.push(rectangle);
        }
    }

    out.sort_by(|a, b| b.area.cmp(&a.area));

    out
}

fn is_point_within_borders(
    point: Point,
    border_points: &HashSet<(usize, usize)>,
    col_len: usize,
    row_len: usize,
) -> bool
{
    if border_points.contains(&(point.i_col, point.i_row)){
        return true;
    }

    // backward col
    let mut saw_border = false;
    for i_col in 0..point.i_col {
        if border_points.contains(&(i_col, point.i_row)) {
            saw_border = true;
            break;
        }
    }
    if !saw_border {
        return false;
    }

    // forward col
    let mut saw_border = false;
    for i_col in point.i_col..col_len {
        if border_points.contains(&(i_col, point.i_row)) {
            saw_border = true;
            break;
        }
    }
    if !saw_border {
        return false;
    }

    // backward row
    let mut saw_border = false;
    for i_row in 0..point.i_row {
        if border_points.contains(&(point.i_col, i_row)) {
            saw_border = true;
            break;
        }
    }
    if !saw_border {
        return false;
    }

    // forward row
    let mut saw_border = false;
    for i_row in point.i_row..row_len {
        if border_points.contains(&(point.i_col, i_row)) {
            saw_border = true;
            break;
        }
    }
    if !saw_border {
        return false;
    }


    return true;
}

fn is_rectangle_valid(
    rectangle: &Rectangle,
    points: &Vec<Point>,
    border_points: &HashSet<(usize, usize)>,
    col_len: usize,
    row_len: usize,
) -> bool
{
    let corner_a = &points[rectangle.point_a_index];
    let corner_b = &points[rectangle.point_b_index];

    let i_col_min = min(corner_a.i_col, corner_b.i_col);
    let i_col_max = max(corner_a.i_col, corner_b.i_col);

    let i_row_min = min(corner_a.i_row, corner_b.i_row);
    let i_row_max = max(corner_a.i_row, corner_b.i_row);

    for i_col in i_col_min..=i_col_max{
        for i_row in i_row_min..i_row_max {
            let current_point = Point {
                i_col,
                i_row,
                class: PointClass::Virtual,
            };

            if !is_point_within_borders(current_point, border_points, col_len, row_len)
            {
                return false;
            }
        }
    }

    return true;
}

fn find_rectangle(
    rectangles: Vec<Rectangle>,
    points: &Vec<Point>,
    border_points: &HashSet<Point>,
    col_len: usize,
    row_len: usize,
) -> Rectangle
{
    let border_coordinates = border_points
        .iter()
        .map(|p| {
            (p.i_col, p.i_row)
        })
        .collect()
    ;

    let out = rectangles
        .into_par_iter()
        .map(|rectangle|{
            {
                if is_rectangle_valid(&rectangle, points, &border_coordinates, col_len, row_len)
                {
                    Some(rectangle)
                } else {
                    None
                }
            }
        })
        .reduce(
            || None,
            |acc, e| {
                match (acc, e) {
                    (Some(a), Some(b)) => {
                        if a.area > b.area {
                            Some(a)
                        } else {
                            Some(b)
                        }
                    },
                    (None, Some(r))
                    |(Some(r), None) => {
                        Some(r)
                    },
                    (None, None) => {
                        None
                    }
                }
            }
        )
    ;

    out.unwrap()

}

fn get_inner_rectangle_points(
    rectangle: &Rectangle, 
    points: &Vec<Point>
) -> HashSet<Point>
{
    let corner_a = &points[rectangle.point_a_index];
    let corner_b = &points[rectangle.point_b_index];

    let i_col_min = min(corner_a.i_col, corner_b.i_col);
    let i_col_max = max(corner_a.i_col, corner_b.i_col);

    let i_row_min = min(corner_a.i_row, corner_b.i_row);
    let i_row_max = max(corner_a.i_row, corner_b.i_row);

    let mut out = HashSet::new();
    for i_col in i_col_min..=i_col_max {
        for i_row in i_row_min..=i_row_max {
            let point = Point {
                i_col,
                i_row,
                class: PointClass::Virtual,
            };

            out.insert(point);
        }
    }

    out
}

fn main() -> std::io::Result<()> {
    let args: Vec<String> = env::args().collect();
    let filename = if args.len() == 1 {
            &io::stdin().lock().lines().next().unwrap()?
    } else {
        &args[1]
    };

    println!("reading");
    let points = get_points_from_csv(filename)?;

    println!("computing rectangles");
    let rectangles = generate_all_rectangles_in_order(&points);

    println!("{:?}", rectangles);

    println!("reducing");
    let compact_points = remove_sparcity_from_points(&points);

    println!("compute_border_points");
    let border_points = compute_border_points(&compact_points);

    println!("max coordinates");
    let (n_cols, n_rows) = get_max_coordinates(&compact_points);

    println!("creating image");
    generate_image(
        &border_points, //: &Vec<(usize, usize)>,
        n_cols, // n_cols: usize,
        n_rows, //n_rows: usize,
        &format!("{}.png", filename)
    );

    let rectangle = find_rectangle(rectangles, &compact_points, &border_points, n_cols, n_rows);
    println!("{:?}", rectangle);

    let mut rectangle_points = get_inner_rectangle_points(&rectangle, &compact_points);

    rectangle_points.extend(border_points);

    generate_image(
        &rectangle_points, //: &Vec<(usize, usize)>,
        n_cols, // n_cols: usize,
        n_rows, //n_rows: usize,
        &format!("{}._with_rectangle.png", filename)
    );

    Ok(())
}