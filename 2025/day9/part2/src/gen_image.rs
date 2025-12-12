extern crate image;


use std::collections::HashSet;
use image::{Rgb, RgbImage};
use tqdm::tqdm;

use super::point::*;

pub fn generate_image(
    points: &HashSet<Point>,
    n_cols: usize,
    n_rows: usize,
    output_path: &str
) {
    // Create a new black image of the specified grid size
    let mut img = RgbImage::new(
        n_cols as u32,
        n_rows as u32
    );

    // Loop through all points and set them to red
    for p in tqdm(points) {
        let x = p.i_col.clone();
        let y = p.i_row.clone();

        let color = match &p.class {
            PointClass::Real => [255, 0, 0],
            PointClass::Created => [0, 255, 0],
            PointClass::Virtual => [0, 0, 255],
        };

        let color = if x == 0 || y == 0 {
            [255, 255, 0]
        } else {
            color
        };

        // Check if the point is within the bounds of the image
//        if x < n_cols && y < n_rows {
            // Set the pixel at (x, y) to red
            let color: Rgb<u8> =  Rgb(color);
            img.put_pixel(x as u32, y as u32, color);  // Red color in RGB format
//        }
    }

    println!("now saving...");
    // Save the image to the specified path
    img.save(output_path).unwrap();
    println!("Image saved to {}", output_path);
}
