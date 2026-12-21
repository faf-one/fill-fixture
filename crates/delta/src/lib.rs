pub fn name() -> &'static str {
    "delta"
}

#[cfg(test)]
mod tests {
    #[test]
    fn name_is_the_crate() {
        assert_eq!(super::name(), "delta");
    }
}
